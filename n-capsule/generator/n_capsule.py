#!/usr/bin/env python3
"""Experimental directory snapshot planner, packager, and integrity checker.

This tool does not interpret source content. A human-reviewed selection plan is
required before package creation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import stat
import sys
import tempfile
import unicodedata
from pathlib import Path, PurePosixPath
from typing import Any, Dict, List, Optional, Set, Tuple, Union


PathInput = Union[str, Path]
MANIFEST_FILENAME = "manifest.json"
PAYLOAD_DIRECTORY = "payload"
CHUNK_SIZE = 1024 * 1024

_WINDOWS_RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$",
}
_WINDOWS_RESERVED_NAMES.update("COM{}".format(number) for number in range(1, 10))
_WINDOWS_RESERVED_NAMES.update("LPT{}".format(number) for number in range(1, 10))
_WINDOWS_RESERVED_NAMES.update("COM{}".format(number) for number in ("\u00b9", "\u00b2", "\u00b3"))
_WINDOWS_RESERVED_NAMES.update("LPT{}".format(number) for number in ("\u00b9", "\u00b2", "\u00b3"))


class CapsuleError(Exception):
    """Raised when a source tree or selection plan is invalid for this prototype."""


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def _validate_portable_path(value: Any) -> str:
    """Validate a conservative path subset suitable for common desktop filesystems."""
    if not isinstance(value, str) or not value:
        raise CapsuleError("path must be a non-empty string")
    if "\\" in value or "\x00" in value:
        raise CapsuleError("path contains a backslash or NUL character")
    if value.startswith("/") or (len(value) >= 2 and value[0].isalpha() and value[1] == ":"):
        raise CapsuleError("absolute or drive-prefixed paths are not supported")

    parts = value.split("/")
    if any(part in ("", ".", "..") for part in parts):
        raise CapsuleError("path contains an empty, current, or parent component")

    for part in parts:
        if unicodedata.normalize("NFC", part) != part:
            raise CapsuleError("path components must use Unicode NFC normalization")
        if part.endswith((".", " ")):
            raise CapsuleError("path components must not end in a dot or space")
        if any(
            character in '<>:"|?*' or unicodedata.category(character) in {"Cc", "Cf", "Cs"}
            for character in part
        ):
            raise CapsuleError("path contains a character unsupported by common desktop filesystems")

        device_stem = part.split(".", 1)[0].rstrip(" .").upper()
        if device_stem in _WINDOWS_RESERVED_NAMES:
            raise CapsuleError("path contains a reserved Windows device name")

    return value


def _validate_path_collection(paths: List[str]) -> None:
    exact: Set[str] = set()
    portable: Dict[str, str] = {}
    for path in paths:
        if path in exact:
            raise CapsuleError("duplicate source or manifest path: {}".format(path))
        exact.add(path)

        parts = path.split("/")
        for end in range(1, len(parts) + 1):
            prefix = "/".join(parts[:end])
            key = unicodedata.normalize("NFC", prefix).casefold()
            previous = portable.get(key)
            if previous is not None and previous != prefix:
                raise CapsuleError(
                    "case-insensitive or Unicode-normalization path collision: {!r} and {!r}".format(
                        previous, prefix
                    )
                )
            portable[key] = prefix


def _relative_name(path: Path, root: Path) -> str:
    return _validate_portable_path(path.relative_to(root).as_posix())


def _path_is_hidden(value: str) -> bool:
    return any(part.startswith(".") for part in value.split("/"))


def _walk_error(error: OSError) -> None:
    raise error


def _hash_regular_file(path: Path) -> Tuple[int, str]:
    flags = os.O_RDONLY
    if hasattr(os, "O_BINARY"):
        flags |= os.O_BINARY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW

    try:
        descriptor = os.open(str(path), flags)
    except OSError as exc:
        raise CapsuleError("cannot open file {}: {}".format(path, exc)) from exc

    hasher = hashlib.sha256()
    total_size = 0
    try:
        with os.fdopen(descriptor, "rb") as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode):
                raise CapsuleError("entry is no longer a regular file: {}".format(path))

            while True:
                block = stream.read(CHUNK_SIZE)
                if not block:
                    break
                total_size += len(block)
                hasher.update(block)

            after = os.fstat(stream.fileno())
            before_state = (
                before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns
            )
            after_state = (
                after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns
            )
            if before_state != after_state or total_size != after.st_size:
                raise CapsuleError("file changed while it was being read: {}".format(path))
    except CapsuleError:
        raise
    except OSError as exc:
        raise CapsuleError("cannot read file {}: {}".format(path, exc)) from exc

    return total_size, hasher.hexdigest()


def _inventory_source(source: Path) -> List[Dict[str, Any]]:
    """Return file candidates and empty-directory candidates with file digests."""
    if source.is_symlink() or not source.is_dir():
        raise CapsuleError("source must be a real directory, not a symlink")

    entries: List[Dict[str, Any]] = []
    all_paths: List[str] = []

    for current, dirnames, filenames in os.walk(
        str(source), topdown=True, followlinks=False, onerror=_walk_error
    ):
        current_path = Path(current)
        dirnames.sort()
        filenames.sort()

        for dirname in list(dirnames):
            item = current_path / dirname
            try:
                item_stat = item.lstat()
            except OSError as exc:
                raise CapsuleError("cannot inspect directory {}: {}".format(item, exc)) from exc
            if stat.S_ISLNK(item_stat.st_mode):
                raise CapsuleError("symbolic links are not supported: {}".format(item))
            if not stat.S_ISDIR(item_stat.st_mode):
                raise CapsuleError("non-directory entry found: {}".format(item))
            all_paths.append(_relative_name(item, source))

        for filename in filenames:
            item = current_path / filename
            try:
                item_stat = item.lstat()
            except OSError as exc:
                raise CapsuleError("cannot inspect file {}: {}".format(item, exc)) from exc
            if stat.S_ISLNK(item_stat.st_mode):
                raise CapsuleError("symbolic links are not supported: {}".format(item))
            if not stat.S_ISREG(item_stat.st_mode):
                raise CapsuleError("only regular files are supported: {}".format(item))

            relative = _relative_name(item, source)
            all_paths.append(relative)
            size_bytes, digest = _hash_regular_file(item)
            entries.append(
                {
                    "path": relative,
                    "type": "file",
                    "size_bytes": size_bytes,
                    "sha256": digest,
                }
            )

        if current_path != source and not dirnames and not filenames:
            relative = _relative_name(current_path, source)
            entries.append({"path": relative, "type": "directory"})

    _validate_path_collection(all_paths)
    entries.sort(key=lambda entry: entry["path"])
    return entries


def _selection_snapshot(entries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    snapshot = []
    for entry in entries:
        snapshot.append(
            {key: value for key, value in entry.items() if key != "selected"}
        )
    snapshot.sort(key=lambda entry: entry["path"])
    return snapshot


def create_selection_plan(source_directory: PathInput, selection_file: PathInput) -> Dict[str, int]:
    """Create a human-reviewable inventory; it is not approved for packaging."""
    source_input = Path(source_directory).expanduser()
    selection_input = Path(selection_file).expanduser()

    if source_input.is_symlink():
        raise CapsuleError("source root must not be a symbolic link")
    if selection_input.is_symlink():
        raise CapsuleError("selection plan must not be a symbolic link")

    try:
        source = source_input.resolve(strict=True)
        selection = selection_input.resolve(strict=False)
    except OSError as exc:
        raise CapsuleError("cannot resolve source or selection path: {}".format(exc)) from exc

    if not source.is_dir():
        raise CapsuleError("source must be an existing directory")
    if _is_within(selection, source):
        raise CapsuleError("selection plan must be stored outside the source directory")
    if selection.exists() or selection.is_symlink():
        raise CapsuleError("selection plan already exists; refusing to overwrite")

    entries = _inventory_source(source)
    plan_entries = []
    for entry in entries:
        row = dict(entry)
        row["selected"] = not _path_is_hidden(entry["path"])
        plan_entries.append(row)

    plan = {"approved": False, "entries": plan_entries}
    selection.parent.mkdir(parents=True, exist_ok=True)
    try:
        with selection.open("x", encoding="utf-8") as stream:
            json.dump(plan, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
    except FileExistsError as exc:
        raise CapsuleError("selection plan appeared during creation; refusing to overwrite") from exc
    except OSError as exc:
        raise CapsuleError("cannot write selection plan: {}".format(exc)) from exc

    return {
        "files": sum(1 for entry in entries if entry["type"] == "file"),
        "empty_directories": sum(1 for entry in entries if entry["type"] == "directory"),
        "default_selected": sum(1 for entry in plan_entries if entry["selected"]),
        "default_excluded": sum(1 for entry in plan_entries if not entry["selected"]),
    }


def _load_selection_plan(selection_file: Path) -> List[Dict[str, Any]]:
    try:
        with selection_file.open("r", encoding="utf-8") as stream:
            plan = json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise CapsuleError("cannot read valid UTF-8 JSON selection plan: {}".format(exc)) from exc

    if not isinstance(plan, dict):
        raise CapsuleError("selection plan root must be a JSON object")
    unknown_root = set(plan) - {"approved", "entries"}
    missing_root = {"approved", "entries"} - set(plan)
    if unknown_root:
        raise CapsuleError("selection plan contains unsupported fields: {}".format(sorted(unknown_root)))
    if missing_root:
        raise CapsuleError("selection plan is missing fields: {}".format(sorted(missing_root)))
    if plan["approved"] is not True:
        raise CapsuleError(
            "selection plan is not approved; review its entries and set approved to true"
        )
    if not isinstance(plan["entries"], list):
        raise CapsuleError("selection plan entries must be a JSON array")

    entries: List[Dict[str, Any]] = []
    paths: List[str] = []
    for index, raw in enumerate(plan["entries"]):
        if not isinstance(raw, dict):
            raise CapsuleError("selection entry {} must be a JSON object".format(index))
        entry_type = raw.get("type")
        if entry_type == "file":
            allowed = {"path", "type", "selected", "size_bytes", "sha256"}
            required = allowed
        elif entry_type == "directory":
            allowed = {"path", "type", "selected"}
            required = allowed
        else:
            raise CapsuleError("unsupported selection entry type at index {}".format(index))

        unknown = set(raw) - allowed
        missing = required - set(raw)
        if unknown:
            raise CapsuleError(
                "selection entry {} has unsupported fields: {}".format(index, sorted(unknown))
            )
        if missing:
            raise CapsuleError(
                "selection entry {} is missing fields: {}".format(index, sorted(missing))
            )

        path = _validate_portable_path(raw["path"])
        if not isinstance(raw["selected"], bool):
            raise CapsuleError("selected must be a boolean for {}".format(path))

        normalized = {"path": path, "type": entry_type, "selected": raw["selected"]}
        if entry_type == "file":
            size_bytes = raw["size_bytes"]
            digest = raw["sha256"]
            if isinstance(size_bytes, bool) or not isinstance(size_bytes, int) or size_bytes < 0:
                raise CapsuleError("invalid size_bytes for {}".format(path))
            if (
                not isinstance(digest, str)
                or len(digest) != 64
                or any(character not in "0123456789abcdef" for character in digest)
            ):
                raise CapsuleError("invalid SHA-256 digest for {}".format(path))
            normalized["size_bytes"] = size_bytes
            normalized["sha256"] = digest

        entries.append(normalized)
        paths.append(path)

    _validate_path_collection(paths)
    entries.sort(key=lambda entry: entry["path"])
    return entries


def _copy_file_and_digest(source_file: Path, destination_file: Path) -> Tuple[int, str]:
    flags = os.O_RDONLY
    if hasattr(os, "O_BINARY"):
        flags |= os.O_BINARY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW

    try:
        descriptor = os.open(str(source_file), flags)
    except OSError as exc:
        raise CapsuleError("cannot open source file {}: {}".format(source_file, exc)) from exc

    hasher = hashlib.sha256()
    total_size = 0
    try:
        with os.fdopen(descriptor, "rb") as source_stream:
            before = os.fstat(source_stream.fileno())
            if not stat.S_ISREG(before.st_mode):
                raise CapsuleError("source changed to a non-regular file: {}".format(source_file))

            destination_file.parent.mkdir(parents=True, exist_ok=True)
            with destination_file.open("xb") as destination_stream:
                while True:
                    block = source_stream.read(CHUNK_SIZE)
                    if not block:
                        break
                    destination_stream.write(block)
                    hasher.update(block)
                    total_size += len(block)

            after = os.fstat(source_stream.fileno())
            before_state = (
                before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns
            )
            after_state = (
                after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns
            )
            if before_state != after_state or total_size != after.st_size:
                raise CapsuleError("source changed while being copied: {}".format(source_file))
    except CapsuleError:
        raise
    except OSError as exc:
        raise CapsuleError("cannot copy {}: {}".format(source_file, exc)) from exc

    return total_size, hasher.hexdigest()


def create_capsule(
    source_directory: PathInput,
    output_directory: PathInput,
    selection_file: PathInput,
) -> Dict[str, int]:
    """Create a package from an approved, reviewed selection plan."""
    source_input = Path(source_directory).expanduser()
    output_input = Path(output_directory).expanduser()
    selection_input = Path(selection_file).expanduser()

    if source_input.is_symlink():
        raise CapsuleError("source root must not be a symbolic link")
    if output_input.is_symlink():
        raise CapsuleError("output path must not be a symbolic link")
    if selection_input.is_symlink():
        raise CapsuleError("selection plan must not be a symbolic link")

    try:
        source = source_input.resolve(strict=True)
        output = output_input.resolve(strict=False)
        selection = selection_input.resolve(strict=True)
    except OSError as exc:
        raise CapsuleError("cannot resolve source, output, or selection path: {}".format(exc)) from exc

    if not source.is_dir():
        raise CapsuleError("source must be an existing directory")
    if not selection.is_file():
        raise CapsuleError("selection plan must be an existing regular file")
    if _is_within(output, source) or _is_within(source, output):
        raise CapsuleError("source and output directories must not contain one another")
    if _is_within(selection, source):
        raise CapsuleError("selection plan must be stored outside the source directory")
    if _is_within(selection, output):
        raise CapsuleError("selection plan must not be inside the package output")

    if output.exists() or output.is_symlink():
        raise CapsuleError("output already exists; refusing to overwrite")

    plan_entries = _load_selection_plan(selection)
    current_entries = _inventory_source(source)
    if _selection_snapshot(plan_entries) != current_entries:
        raise CapsuleError(
            "source changed after the selection plan was created; regenerate and review the plan"
        )

    selected_entries = [entry for entry in plan_entries if entry["selected"]]
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        temporary = Path(
            tempfile.mkdtemp(prefix=".{}-tmp-".format(output.name or "package"), dir=str(output.parent))
        )
    except OSError as exc:
        raise CapsuleError("cannot create temporary package directory: {}".format(exc)) from exc

    try:
        payload_root = temporary / PAYLOAD_DIRECTORY
        payload_root.mkdir()
        manifest_entries: List[Dict[str, Any]] = []

        for entry in selected_entries:
            relative = PurePosixPath(entry["path"])
            target = payload_root.joinpath(*relative.parts)
            source_item = source.joinpath(*relative.parts)

            if entry["type"] == "directory":
                target.mkdir(parents=True, exist_ok=True)
                manifest_entries.append({"path": entry["path"], "type": "directory"})
                continue

            size_bytes, digest = _copy_file_and_digest(source_item, target)
            if size_bytes != entry["size_bytes"] or digest != entry["sha256"]:
                raise CapsuleError(
                    "selected source file changed after review: {}".format(entry["path"])
                )
            manifest_entries.append(
                {
                    "path": entry["path"],
                    "type": "file",
                    "size_bytes": size_bytes,
                    "sha256": digest,
                }
            )

        # Best-effort race detection; this is not an atomic filesystem snapshot.
        after_entries = _inventory_source(source)
        if after_entries != current_entries:
            raise CapsuleError(
                "source changed during package creation; discard this output and create a new plan"
            )

        manifest = {"entries": manifest_entries}
        manifest_text = json.dumps(
            manifest, ensure_ascii=False, indent=2, sort_keys=True
        ) + "\n"
        (temporary / MANIFEST_FILENAME).write_text(manifest_text, encoding="utf-8")

        if output.exists() or output.is_symlink():
            raise CapsuleError("output appeared during creation; refusing to overwrite")
        os.rename(str(temporary), str(output))
    except Exception:
        shutil.rmtree(str(temporary), ignore_errors=True)
        raise

    return {
        "files": sum(1 for entry in selected_entries if entry["type"] == "file"),
        "empty_directories": sum(1 for entry in selected_entries if entry["type"] == "directory"),
    }


def _add_issue(
    issues: List[Dict[str, Any]],
    kind: str,
    message: str,
    path: Optional[str] = None,
    field: Optional[str] = None,
) -> None:
    issue: Dict[str, Any] = {"kind": kind, "message": message}
    if path is not None:
        issue["path"] = path
    if field is not None:
        issue["field"] = field
    issues.append(issue)


def _scan_payload(payload_root: Path, issues: List[Dict[str, Any]]) -> Tuple[Set[str], Set[str], Set[str]]:
    actual_files: Set[str] = set()
    actual_directories: Set[str] = set()
    unsupported_paths: Set[str] = set()
    all_paths: List[str] = []

    for current, dirnames, filenames in os.walk(
        str(payload_root), topdown=True, followlinks=False, onerror=_walk_error
    ):
        current_path = Path(current)

        for dirname in list(dirnames):
            item = current_path / dirname
            relative = item.relative_to(payload_root).as_posix()
            try:
                item_stat = item.lstat()
            except OSError as exc:
                _add_issue(issues, "unsupported_item", "cannot inspect directory: {}".format(exc), relative)
                unsupported_paths.add(relative)
                dirnames.remove(dirname)
                continue
            if not stat.S_ISDIR(item_stat.st_mode) or stat.S_ISLNK(item_stat.st_mode):
                _add_issue(issues, "unsupported_item", "payload directory entry is not a real directory", relative)
                unsupported_paths.add(relative)
                dirnames.remove(dirname)
                continue
            try:
                _validate_portable_path(relative)
            except CapsuleError as exc:
                _add_issue(issues, "unsupported_path", str(exc), relative)
                unsupported_paths.add(relative)
                dirnames.remove(dirname)
                continue
            actual_directories.add(relative)
            all_paths.append(relative)

        for filename in filenames:
            item = current_path / filename
            relative = item.relative_to(payload_root).as_posix()
            try:
                item_stat = item.lstat()
            except OSError as exc:
                _add_issue(issues, "unsupported_item", "cannot inspect file: {}".format(exc), relative)
                unsupported_paths.add(relative)
                continue
            if not stat.S_ISREG(item_stat.st_mode) or stat.S_ISLNK(item_stat.st_mode):
                _add_issue(issues, "unsupported_item", "payload file entry is not a regular file", relative)
                unsupported_paths.add(relative)
                continue
            try:
                _validate_portable_path(relative)
            except CapsuleError as exc:
                _add_issue(issues, "unsupported_path", str(exc), relative)
                unsupported_paths.add(relative)
                continue
            actual_files.add(relative)
            all_paths.append(relative)

    portable: Dict[str, str] = {}
    for path in all_paths:
        parts = path.split("/")
        for end in range(1, len(parts) + 1):
            prefix = "/".join(parts[:end])
            key = unicodedata.normalize("NFC", prefix).casefold()
            previous = portable.get(key)
            if previous is not None and previous != prefix:
                _add_issue(
                    issues,
                    "path_collision",
                    "payload paths collide on common case-insensitive or normalized filesystems",
                    prefix,
                )
                unsupported_paths.add(path)
                unsupported_paths.add(previous)
            else:
                portable[key] = prefix

    return actual_files, actual_directories, unsupported_paths


def verify_capsule(package_directory: PathInput) -> Dict[str, Any]:
    """Return a structured local integrity report; this is not a transfer receipt."""
    issues: List[Dict[str, Any]] = []
    unchecked: List[Dict[str, str]] = []
    checked_files: List[str] = []
    checked_directories: List[str] = []
    declared_files: Dict[str, Dict[str, Any]] = {}
    declared_file_paths: Set[str] = set()
    declared_directories: Set[str] = set()

    report: Dict[str, Any] = {
        "result": "invalid",
        "manifest_state": "unreadable",
        "declared": {"entries": 0, "files": 0, "empty_directories": 0, "paths": []},
        "received": {"files": 0, "directories": 0, "unsupported": 0, "paths": []},
        "checked": {"files": 0, "directories": 0, "paths": []},
        "unchecked": unchecked,
        "issues": issues,
    }

    package_input = Path(package_directory).expanduser()
    if package_input.is_symlink():
        _add_issue(issues, "unsupported_package_root", "package root must not be a symbolic link")
        return report
    try:
        package = package_input.resolve(strict=True)
    except OSError as exc:
        _add_issue(issues, "package_unavailable", str(exc))
        return report
    if not package.is_dir():
        _add_issue(issues, "package_unavailable", "package path is not a directory")
        return report

    try:
        root_items = {item.name for item in package.iterdir()}
    except OSError as exc:
        _add_issue(issues, "package_unreadable", str(exc))
        return report

    expected_root = {MANIFEST_FILENAME, PAYLOAD_DIRECTORY}
    for extra in sorted(root_items - expected_root):
        _add_issue(
            issues,
            "unsupported_root_entry",
            "package root contains an unsupported entry",
            extra,
        )
    if MANIFEST_FILENAME not in root_items:
        _add_issue(issues, "manifest_missing", "manifest.json is missing")
        return report

    manifest_path = package / MANIFEST_FILENAME
    try:
        manifest_stat = manifest_path.lstat()
        if not stat.S_ISREG(manifest_stat.st_mode) or stat.S_ISLNK(manifest_stat.st_mode):
            _add_issue(issues, "manifest_unsupported", "manifest.json is not a regular file")
            return report
        with manifest_path.open("r", encoding="utf-8") as stream:
            manifest = json.load(stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        _add_issue(issues, "manifest_invalid", "cannot read valid UTF-8 JSON manifest: {}".format(exc))
        return report

    if not isinstance(manifest, dict):
        _add_issue(issues, "manifest_invalid", "manifest root must be a JSON object")
        return report

    unknown_root_fields = sorted(set(manifest) - {"entries"})
    for field in unknown_root_fields:
        _add_issue(
            issues,
            "unsupported_manifest_field",
            "unknown manifest fields are not silently ignored",
            field=field,
        )
    if "entries" not in manifest or not isinstance(manifest["entries"], list):
        _add_issue(issues, "manifest_entries_invalid", "manifest entries must be a JSON array")
        return report

    report["manifest_state"] = "read"
    raw_entries = manifest["entries"]
    paths: List[str] = []

    for index, raw in enumerate(raw_entries):
        if not isinstance(raw, dict):
            _add_issue(issues, "manifest_entry_invalid", "entry must be a JSON object", str(index))
            continue

        entry_type = raw.get("type")
        if entry_type == "file":
            allowed = {"path", "type", "size_bytes", "sha256"}
            required = allowed
        elif entry_type == "directory":
            allowed = {"path", "type"}
            required = allowed
        else:
            _add_issue(
                issues,
                "unsupported_entry_type",
                "entry type must be file or directory",
                str(index),
            )
            continue

        for field in sorted(set(raw) - allowed):
            _add_issue(
                issues,
                "unsupported_entry_field",
                "unknown entry fields are not silently ignored",
                str(index),
                field,
            )
        missing = required - set(raw)
        if missing:
            _add_issue(
                issues,
                "manifest_entry_invalid",
                "entry is missing required fields: {}".format(sorted(missing)),
                str(index),
            )
            continue

        try:
            path = _validate_portable_path(raw["path"])
        except CapsuleError as exc:
            _add_issue(issues, "unsupported_path", str(exc), str(raw.get("path")))
            continue

        if path in paths:
            _add_issue(issues, "duplicate_declaration", "path is declared more than once", path)
            continue
        paths.append(path)

        if entry_type == "file":
            declared_file_paths.add(path)
            size_bytes = raw["size_bytes"]
            digest = raw["sha256"]
            if isinstance(size_bytes, bool) or not isinstance(size_bytes, int) or size_bytes < 0:
                _add_issue(issues, "manifest_entry_invalid", "invalid size_bytes", path)
                unchecked.append({"path": path, "reason": "invalid-declaration"})
                continue
            if (
                not isinstance(digest, str)
                or len(digest) != 64
                or any(character not in "0123456789abcdef" for character in digest)
            ):
                _add_issue(issues, "manifest_entry_invalid", "invalid SHA-256 digest", path)
                unchecked.append({"path": path, "reason": "invalid-declaration"})
                continue
            declared_files[path] = {"size_bytes": size_bytes, "sha256": digest}
        else:
            declared_directories.add(path)

    portable_declarations: Dict[str, str] = {}
    for path in paths:
        parts = path.split("/")
        for end in range(1, len(parts) + 1):
            prefix = "/".join(parts[:end])
            key = unicodedata.normalize("NFC", prefix).casefold()
            previous = portable_declarations.get(key)
            if previous is not None and previous != prefix:
                _add_issue(
                    issues,
                    "path_collision",
                    "declarations collide on common case-insensitive or normalized filesystems",
                    prefix,
                )
            else:
                portable_declarations[key] = prefix

    file_paths = set(declared_file_paths)
    for file_path in file_paths:
        parts = PurePosixPath(file_path).parts
        for end in range(1, len(parts)):
            parent = PurePosixPath(*parts[:end]).as_posix()
            if parent in file_paths:
                _add_issue(
                    issues,
                    "declaration_type_conflict",
                    "a declared file is also required as a parent directory",
                    parent,
                )

    report["declared"] = {
        "entries": len(declared_file_paths) + len(declared_directories),
        "files": len(declared_file_paths),
        "empty_directories": len(declared_directories),
        "paths": sorted(list(declared_file_paths) + list(declared_directories)),
    }

    for directory_path in sorted(declared_directories):
        prefix = directory_path + "/"
        if any(path.startswith(prefix) for path in declared_file_paths | declared_directories):
            _add_issue(
                issues,
                "declaration_type_conflict",
                "directory entry is not empty because another entry is nested below it",
                directory_path,
            )

    if PAYLOAD_DIRECTORY not in root_items:
        _add_issue(issues, "payload_missing", "payload directory is missing")
        unchecked.extend(
            {"path": path, "reason": "payload-missing"}
            for path in report["declared"]["paths"]
        )
        return report

    payload_root = package / PAYLOAD_DIRECTORY
    try:
        payload_stat = payload_root.lstat()
    except OSError as exc:
        _add_issue(issues, "payload_unavailable", str(exc))
        unchecked.extend(
            {"path": path, "reason": "payload-unavailable"}
            for path in report["declared"]["paths"]
        )
        return report
    if not stat.S_ISDIR(payload_stat.st_mode) or stat.S_ISLNK(payload_stat.st_mode):
        _add_issue(issues, "payload_unsupported", "payload must be a real directory")
        unchecked.extend(
            {"path": path, "reason": "payload-unsupported"}
            for path in report["declared"]["paths"]
        )
        return report

    try:
        actual_files, actual_directories, unsupported_paths = _scan_payload(payload_root, issues)
    except OSError as exc:
        _add_issue(issues, "payload_unreadable", "cannot scan payload: {}".format(exc))
        unchecked.extend(
            {"path": path, "reason": "payload-unreadable"}
            for path in report["declared"]["paths"]
        )
        return report

    expected_directories: Set[str] = set(declared_directories)
    for path in list(file_paths) + list(declared_directories):
        parts = PurePosixPath(path).parts
        for end in range(1, len(parts)):
            expected_directories.add(PurePosixPath(*parts[:end]).as_posix())

    for path in sorted(declared_files):
        if path in unsupported_paths:
            unchecked.append({"path": path, "reason": "unsupported"})
            continue
        if path not in actual_files:
            if path in actual_directories:
                _add_issue(issues, "type_mismatch", "declared file is a directory", path)
                unchecked.append({"path": path, "reason": "type-mismatch"})
            else:
                _add_issue(issues, "missing", "declared file is missing", path)
                unchecked.append({"path": path, "reason": "missing"})
            continue

        try:
            size_bytes, digest = _hash_regular_file(payload_root.joinpath(*PurePosixPath(path).parts))
        except CapsuleError as exc:
            _add_issue(issues, "unsupported_item", str(exc), path)
            unchecked.append({"path": path, "reason": "unreadable"})
            continue

        checked_files.append(path)
        expected = declared_files[path]
        if size_bytes != expected["size_bytes"] or digest != expected["sha256"]:
            _add_issue(issues, "altered", "received file does not match its declared size or digest", path)

    for path in sorted(expected_directories):
        if path in unsupported_paths:
            unchecked.append({"path": path, "reason": "unsupported"})
        elif path in actual_directories:
            checked_directories.append(path)
        elif path in actual_files:
            _add_issue(issues, "type_mismatch", "declared directory is a file", path)
            unchecked.append({"path": path, "reason": "type-mismatch"})
        else:
            _add_issue(issues, "missing", "required directory is missing", path)
            unchecked.append({"path": path, "reason": "missing"})

    for path in sorted(actual_files - file_paths - unsupported_paths):
        _add_issue(issues, "undeclared", "received file is not in the declaration", path)
    for path in sorted(actual_directories - expected_directories - unsupported_paths):
        _add_issue(issues, "undeclared", "received directory is not required by the declaration", path)

    report["received"] = {
        "files": len(actual_files),
        "directories": len(actual_directories),
        "unsupported": len(unsupported_paths),
        "paths": sorted(actual_files | actual_directories | unsupported_paths),
    }
    report["checked"] = {
        "files": len(checked_files),
        "directories": len(checked_directories),
        "paths": sorted(checked_files + checked_directories),
    }
    report["result"] = "valid" if not issues else "invalid"
    return report


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Plan, create, and inspect an experimental directory snapshot."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    plan_parser = subparsers.add_parser(
        "plan", help="create a reviewable file-selection plan"
    )
    plan_parser.add_argument("source", help="source directory to inspect")
    plan_parser.add_argument("selection", help="new selection JSON path outside the source directory")

    create_parser = subparsers.add_parser(
        "create", help="create a package from an approved selection plan"
    )
    create_parser.add_argument("source", help="source directory")
    create_parser.add_argument("output", help="new package directory (no special suffix required)")
    create_parser.add_argument(
        "--selection", required=True, help="approved selection JSON produced by the plan command"
    )

    verify_parser = subparsers.add_parser(
        "verify", help="produce a local integrity report for a package"
    )
    verify_parser.add_argument("package", help="package directory")

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "plan":
            result = create_selection_plan(args.source, args.selection)
            print(
                "Selection plan created: {} files, {} empty directories; "
                "{} selected by default, {} hidden-path entries excluded by default. "
                "Review the plan and set approved to true before packaging.".format(
                    result["files"],
                    result["empty_directories"],
                    result["default_selected"],
                    result["default_excluded"],
                )
            )
            return 0

        if args.command == "create":
            result = create_capsule(args.source, args.output, args.selection)
            print(
                "Package created: {} files, {} explicitly selected empty directories.".format(
                    result["files"], result["empty_directories"]
                )
            )
            return 0

        report = verify_capsule(args.package)
        print(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True))
        return 0 if report["result"] == "valid" else 1

    except (CapsuleError, OSError) as exc:
        print("error: {}".format(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
