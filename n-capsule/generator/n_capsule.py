#!/usr/bin/env python3
"""Experimental N-Capsule directory generator and verifier.

This reference implementation copies source bytes; it does not interpret them.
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
from pathlib import Path, PurePosixPath
from typing import Any


FORMAT_ID = "n-capsule"
FORMAT_VERSION = "0.1.0-draft"
PAYLOAD_DIRECTORY = "payload"
MANIFEST_FILENAME = "manifest.json"
CHUNK_SIZE = 1024 * 1024


class CapsuleError(Exception):
    """Raised when a source tree or capsule is invalid for this draft."""


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def _relative_name(path: Path, root: Path) -> str:
    value = path.relative_to(root).as_posix()
    if "\\" in value or "\x00" in value:
        raise CapsuleError(f"source path cannot be represented safely in this draft: {value!r}")
    if len(value) >= 2 and value[0].isalpha() and value[1] == ":":
        raise CapsuleError(f"drive-prefixed source paths are not supported: {value!r}")
    return value


def _walk_error(error: OSError) -> None:
    raise error


def _scan_source(source: Path) -> list[dict[str, str]]:
    if source.is_symlink():
        raise CapsuleError(f"source root must not be a symbolic link: {source}")
    if not source.exists() or not source.is_dir():
        raise CapsuleError(f"source must be an existing directory: {source}")

    entries: list[dict[str, str]] = []

    for current, dirnames, filenames in os.walk(
        source, topdown=True, followlinks=False, onerror=_walk_error
    ):
        current_path = Path(current)
        dirnames.sort()
        filenames.sort()

        for dirname in dirnames:
            item = current_path / dirname
            if item.is_symlink():
                raise CapsuleError(f"symbolic links are not supported: {item}")
            if not item.is_dir():
                raise CapsuleError(f"non-directory entry found in directory list: {item}")
            entries.append({"path": _relative_name(item, source), "type": "directory"})

        for filename in filenames:
            item = current_path / filename
            try:
                item_stat = item.lstat()
            except OSError as exc:
                raise CapsuleError(f"cannot inspect source entry {item}: {exc}") from exc
            if stat.S_ISLNK(item_stat.st_mode):
                raise CapsuleError(f"symbolic links are not supported: {item}")
            if not stat.S_ISREG(item_stat.st_mode):
                raise CapsuleError(f"only regular files are supported: {item}")
            entries.append({"path": _relative_name(item, source), "type": "file"})

    entries.sort(key=lambda entry: entry["path"])
    return entries


def _copy_file_and_digest(source_file: Path, destination_file: Path) -> tuple[int, str]:
    flags = os.O_RDONLY
    if hasattr(os, "O_BINARY"):
        flags |= os.O_BINARY
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW

    try:
        source_fd = os.open(source_file, flags)
    except OSError as exc:
        raise CapsuleError(f"cannot open source file {source_file}: {exc}") from exc

    hasher = hashlib.sha256()
    total_size = 0

    try:
        with os.fdopen(source_fd, "rb") as source_stream:
            before = os.fstat(source_stream.fileno())
            if not stat.S_ISREG(before.st_mode):
                raise CapsuleError(f"source changed to a non-regular file: {source_file}")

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
            stable_before = (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns)
            stable_after = (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns)
            if stable_before != stable_after or total_size != after.st_size:
                raise CapsuleError(f"source file changed while being copied: {source_file}")
    except CapsuleError:
        raise
    except OSError as exc:
        raise CapsuleError(f"failed to copy {source_file}: {exc}") from exc

    return total_size, hasher.hexdigest()


def create_capsule(source_directory: str | Path, output_directory: str | Path) -> dict[str, int]:
    """Create a new capsule directory without overwriting an existing path."""
    source_input = Path(source_directory).expanduser()
    output_input = Path(output_directory).expanduser()

    if source_input.is_symlink():
        raise CapsuleError(f"source root must not be a symbolic link: {source_input}")
    if output_input.is_symlink():
        raise CapsuleError(f"output path must not be a symbolic link: {output_input}")

    try:
        source = source_input.resolve(strict=True)
        output = output_input.resolve(strict=False)
    except OSError as exc:
        raise CapsuleError(f"cannot resolve source or output path: {exc}") from exc

    if not source.is_dir():
        raise CapsuleError(f"source must be an existing directory: {source}")

    if _is_within(output, source) or _is_within(source, output):
        raise CapsuleError("source and output directories must not contain one another")

    if output.exists() or output.is_symlink():
        raise CapsuleError(f"output already exists; refusing to overwrite: {output}")

    entries = _scan_source(source)

    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        temporary = Path(
            tempfile.mkdtemp(prefix=f".{output.name or 'capsule'}.tmp-", dir=output.parent)
        )
    except OSError as exc:
        raise CapsuleError(f"cannot create temporary output directory: {exc}") from exc

    try:
        payload_root = temporary / PAYLOAD_DIRECTORY
        payload_root.mkdir()

        manifest_entries: list[dict[str, Any]] = []

        for entry in entries:
            relative = PurePosixPath(entry["path"])
            target = payload_root.joinpath(*relative.parts)

            if entry["type"] == "directory":
                target.mkdir(parents=True, exist_ok=True)
                manifest_entries.append({"path": entry["path"], "type": "directory"})
                continue

            source_file = source.joinpath(*relative.parts)
            size_bytes, digest = _copy_file_and_digest(source_file, target)
            manifest_entries.append(
                {
                    "path": entry["path"],
                    "type": "file",
                    "size_bytes": size_bytes,
                    "digest": {"algorithm": "sha256", "value": digest},
                }
            )

        # Detect additions/removals/type changes while the source tree was being copied.
        if _scan_source(source) != entries:
            raise CapsuleError("source directory structure changed while the capsule was being created")

        manifest = {
            "format": FORMAT_ID,
            "format_version": FORMAT_VERSION,
            "payload_directory": PAYLOAD_DIRECTORY,
            "entries": manifest_entries,
        }
        manifest_text = json.dumps(
            manifest, ensure_ascii=False, indent=2, sort_keys=True
        ) + "\n"
        (temporary / MANIFEST_FILENAME).write_text(manifest_text, encoding="utf-8")

        if output.exists() or output.is_symlink():
            raise CapsuleError(f"output appeared during creation; refusing to overwrite: {output}")
        os.rename(temporary, output)
    except Exception:
        shutil.rmtree(temporary, ignore_errors=True)
        raise

    return {
        "files": sum(1 for item in entries if item["type"] == "file"),
        "directories": sum(1 for item in entries if item["type"] == "directory"),
    }


def _validate_manifest_path(value: Any) -> str:
    if not isinstance(value, str) or not value:
        raise CapsuleError("manifest entry path must be a non-empty string")
    if "\\" in value or "\x00" in value:
        raise CapsuleError(f"manifest path contains a disallowed character: {value!r}")
    if len(value) >= 2 and value[0].isalpha() and value[1] == ":":
        raise CapsuleError(f"drive-prefixed manifest paths are not supported: {value!r}")

    parsed = PurePosixPath(value)
    if parsed.is_absolute() or parsed.as_posix() != value:
        raise CapsuleError(f"manifest path is not a normalized relative path: {value!r}")
    if any(part in ("", ".", "..") for part in value.split("/")):
        raise CapsuleError(f"manifest path contains an unsafe component: {value!r}")
    return value


def _scan_capsule_payload(payload_root: Path) -> tuple[set[str], set[str]]:
    actual_files: set[str] = set()
    actual_directories: set[str] = set()

    for current, dirnames, filenames in os.walk(
        payload_root, topdown=True, followlinks=False, onerror=_walk_error
    ):
        current_path = Path(current)
        dirnames.sort()
        filenames.sort()

        for dirname in dirnames:
            item = current_path / dirname
            if item.is_symlink():
                raise CapsuleError(f"symbolic link found in payload: {item}")
            if not item.is_dir():
                raise CapsuleError(f"invalid directory entry in payload: {item}")
            actual_directories.add(_relative_name(item, payload_root))

        for filename in filenames:
            item = current_path / filename
            try:
                item_stat = item.lstat()
            except OSError as exc:
                raise CapsuleError(f"cannot inspect payload entry {item}: {exc}") from exc
            if stat.S_ISLNK(item_stat.st_mode):
                raise CapsuleError(f"symbolic link found in payload: {item}")
            if not stat.S_ISREG(item_stat.st_mode):
                raise CapsuleError(f"non-regular file found in payload: {item}")
            actual_files.add(_relative_name(item, payload_root))

    return actual_files, actual_directories


def _file_digest(path: Path) -> tuple[int, str]:
    hasher = hashlib.sha256()
    total_size = 0
    try:
        with path.open("rb") as stream:
            while True:
                block = stream.read(CHUNK_SIZE)
                if not block:
                    break
                total_size += len(block)
                hasher.update(block)
    except OSError as exc:
        raise CapsuleError(f"cannot read payload file {path}: {exc}") from exc
    return total_size, hasher.hexdigest()


def verify_capsule(package_directory: str | Path) -> dict[str, int]:
    """Verify the package structure and payload bytes against manifest.json."""
    package_input = Path(package_directory).expanduser()
    if package_input.is_symlink():
        raise CapsuleError(f"capsule root must not be a symbolic link: {package_input}")

    try:
        package = package_input.resolve(strict=True)
    except OSError as exc:
        raise CapsuleError(f"capsule path does not exist or cannot be resolved: {exc}") from exc

    if not package.is_dir():
        raise CapsuleError(f"capsule must be a directory: {package}")

    try:
        root_items = {item.name for item in package.iterdir()}
    except OSError as exc:
        raise CapsuleError(f"cannot list capsule directory: {exc}") from exc

    expected_root_items = {MANIFEST_FILENAME, PAYLOAD_DIRECTORY}
    if root_items != expected_root_items:
        raise CapsuleError(
            f"capsule root must contain exactly {sorted(expected_root_items)}; found {sorted(root_items)}"
        )

    manifest_path = package / MANIFEST_FILENAME
    payload_root = package / PAYLOAD_DIRECTORY

    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise CapsuleError("manifest.json must be a regular file")
    if payload_root.is_symlink() or not payload_root.is_dir():
        raise CapsuleError("payload must be a regular directory")

    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise CapsuleError(f"cannot read valid UTF-8 JSON manifest: {exc}") from exc

    if not isinstance(manifest, dict):
        raise CapsuleError("manifest root must be a JSON object")
    if manifest.get("format") != FORMAT_ID:
        raise CapsuleError(f"unsupported capsule format: {manifest.get('format')!r}")
    if manifest.get("format_version") != FORMAT_VERSION:
        raise CapsuleError(
            f"unsupported format version: {manifest.get('format_version')!r}"
        )
    if manifest.get("payload_directory") != PAYLOAD_DIRECTORY:
        raise CapsuleError("manifest payload_directory must be 'payload'")

    raw_entries = manifest.get("entries")
    if not isinstance(raw_entries, list):
        raise CapsuleError("manifest entries must be a JSON array")

    expected_files: dict[str, dict[str, Any]] = {}
    expected_directories: set[str] = set()
    all_paths: set[str] = set()

    for index, raw_entry in enumerate(raw_entries):
        if not isinstance(raw_entry, dict):
            raise CapsuleError(f"manifest entry {index} must be a JSON object")

        relative = _validate_manifest_path(raw_entry.get("path"))
        if relative in all_paths:
            raise CapsuleError(f"duplicate manifest path: {relative}")
        all_paths.add(relative)

        entry_type = raw_entry.get("type")
        if entry_type == "directory":
            expected_directories.add(relative)
        elif entry_type == "file":
            size_bytes = raw_entry.get("size_bytes")
            digest = raw_entry.get("digest")
            if isinstance(size_bytes, bool) or not isinstance(size_bytes, int) or size_bytes < 0:
                raise CapsuleError(f"invalid size_bytes for {relative}")
            if not isinstance(digest, dict) or digest.get("algorithm") != "sha256":
                raise CapsuleError(f"unsupported or missing digest for {relative}")
            digest_value = digest.get("value")
            if (
                not isinstance(digest_value, str)
                or len(digest_value) != 64
                or any(character not in "0123456789abcdef" for character in digest_value)
            ):
                raise CapsuleError(f"invalid SHA-256 digest value for {relative}")
            expected_files[relative] = {
                "size_bytes": size_bytes,
                "sha256": digest_value,
            }
        else:
            raise CapsuleError(f"unsupported entry type for {relative}: {entry_type!r}")

    for file_path in expected_files:
        parts = PurePosixPath(file_path).parts
        for end in range(1, len(parts)):
            parent = PurePosixPath(*parts[:end]).as_posix()
            if parent in expected_files:
                raise CapsuleError(f"file path is used as a parent directory: {parent}")

    actual_files, actual_directories = _scan_capsule_payload(payload_root)
    if actual_files != set(expected_files):
        missing = sorted(set(expected_files) - actual_files)
        unexpected = sorted(actual_files - set(expected_files))
        raise CapsuleError(
            f"payload file set does not match manifest (missing={missing}, unexpected={unexpected})"
        )
    if actual_directories != expected_directories:
        missing = sorted(expected_directories - actual_directories)
        unexpected = sorted(actual_directories - expected_directories)
        raise CapsuleError(
            f"payload directory set does not match manifest (missing={missing}, unexpected={unexpected})"
        )

    for relative, expected in expected_files.items():
        payload_file = payload_root.joinpath(*PurePosixPath(relative).parts)
        size_bytes, digest_value = _file_digest(payload_file)
        if size_bytes != expected["size_bytes"]:
            raise CapsuleError(
                f"size mismatch for {relative}: expected {expected['size_bytes']}, got {size_bytes}"
            )
        if digest_value != expected["sha256"]:
            raise CapsuleError(f"SHA-256 mismatch for {relative}")

    return {"files": len(expected_files), "directories": len(expected_directories)}


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create and verify experimental N-Capsule directory packages."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    create_parser = subparsers.add_parser("create", help="create a new capsule from a directory")
    create_parser.add_argument("source", help="source directory to package")
    create_parser.add_argument("output", help="new output capsule directory")

    verify_parser = subparsers.add_parser("verify", help="verify a capsule against its manifest")
    verify_parser.add_argument("package", help="capsule directory to verify")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    try:
        if args.command == "create":
            result = create_capsule(args.source, args.output)
            print(
                f"Created N-Capsule: {args.output} "
                f"({result['files']} files, {result['directories']} directories)"
            )
        elif args.command == "verify":
            result = verify_capsule(args.package)
            print(
                f"Verified N-Capsule: {args.package} "
                f"({result['files']} files, {result['directories']} directories)"
            )
        else:
            parser.error("unknown command")
    except (CapsuleError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
