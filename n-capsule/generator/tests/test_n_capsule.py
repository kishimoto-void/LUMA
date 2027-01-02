from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path

from n_capsule import (
    CapsuleError,
    create_capsule,
    create_selection_plan,
    verify_capsule,
)


class NCapsuleGeneratorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.source = self.root / "source"
        self.source.mkdir()
        self.selection = self.root / "selection.json"

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def make_plan(self) -> dict:
        create_selection_plan(self.source, self.selection)
        return json.loads(self.selection.read_text(encoding="utf-8"))

    def approve_plan(self, plan: dict) -> None:
        plan["approved"] = True
        self.selection.write_text(
            json.dumps(plan, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def test_plan_requires_human_approval_and_excludes_hidden_paths_by_default(self) -> None:
        (self.source / "visible.txt").write_text("visible", encoding="utf-8")
        (self.source / ".secret").write_text("secret", encoding="utf-8")
        hidden_directory = self.source / ".private"
        hidden_directory.mkdir()
        (hidden_directory / "notes.txt").write_text("private", encoding="utf-8")

        result = create_selection_plan(self.source, self.selection)
        plan = json.loads(self.selection.read_text(encoding="utf-8"))
        selected = {entry["path"]: entry["selected"] for entry in plan["entries"]}

        self.assertEqual(result["files"], 3)
        self.assertEqual(selected["visible.txt"], True)
        self.assertEqual(selected[".secret"], False)
        self.assertEqual(selected[".private/notes.txt"], False)
        self.assertFalse(plan["approved"])

        with self.assertRaises(CapsuleError):
            create_capsule(self.source, self.root / "package", self.selection)

    def test_only_reviewed_entries_are_packaged_and_hidden_files_require_opt_in(self) -> None:
        (self.source / "public.txt").write_text("public", encoding="utf-8")
        (self.source / ".secret").write_text("secret", encoding="utf-8")
        (self.source / "exclude.txt").write_text("exclude", encoding="utf-8")
        (self.source / "empty").mkdir()

        plan = self.make_plan()
        for entry in plan["entries"]:
            if entry["path"] == "exclude.txt":
                entry["selected"] = False
            if entry["path"] == ".secret":
                entry["selected"] = True
        self.approve_plan(plan)

        output = self.root / "package"
        result = create_capsule(self.source, output, self.selection)
        manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
        paths = {entry["path"] for entry in manifest["entries"]}

        self.assertEqual(result, {"files": 2, "empty_directories": 1})
        self.assertEqual(paths, {"public.txt", ".secret", "empty"})
        self.assertEqual((output / "payload" / ".secret").read_text(encoding="utf-8"), "secret")
        self.assertFalse((output / "payload" / "exclude.txt").exists())
        self.assertEqual(verify_capsule(output)["result"], "valid")

    def test_changed_source_file_invalidates_selection_plan(self) -> None:
        (self.source / "item.txt").write_text("before", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        (self.source / "item.txt").write_text("after", encoding="utf-8")

        with self.assertRaisesRegex(CapsuleError, "source changed"):
            create_capsule(self.source, self.root / "package", self.selection)

    def test_new_source_entry_invalidates_selection_plan(self) -> None:
        (self.source / "item.txt").write_text("before", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        (self.source / "new.txt").write_text("new", encoding="utf-8")

        with self.assertRaisesRegex(CapsuleError, "source changed"):
            create_capsule(self.source, self.root / "package", self.selection)

    def test_existing_output_is_never_overwritten(self) -> None:
        (self.source / "item.txt").write_text("source", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        output = self.root / "existing"
        output.mkdir()
        marker = output / "keep.txt"
        marker.write_text("keep", encoding="utf-8")

        with self.assertRaises(CapsuleError):
            create_capsule(self.source, output, self.selection)

        self.assertEqual(marker.read_text(encoding="utf-8"), "keep")

    def test_dangling_output_symlink_is_rejected(self) -> None:
        (self.source / "item.txt").write_text("source", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        output = self.root / "dangling-output"
        target = self.root / "missing-target"

        try:
            os.symlink(target, output)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links are unavailable in this environment")

        with self.assertRaises(CapsuleError):
            create_capsule(self.source, output, self.selection)

        self.assertTrue(output.is_symlink())

    def test_source_and_output_must_not_contain_one_another(self) -> None:
        plan = self.make_plan()
        self.approve_plan(plan)
        with self.assertRaises(CapsuleError):
            create_capsule(self.source, self.source / "nested-output", self.selection)

    def test_verification_reports_missing_altered_and_undeclared_separately(self) -> None:
        (self.source / "missing.txt").write_text("original missing", encoding="utf-8")
        (self.source / "altered.txt").write_text("original altered", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        output = self.root / "package"
        create_capsule(self.source, output, self.selection)

        (output / "payload" / "missing.txt").unlink()
        (output / "payload" / "altered.txt").write_text("changed", encoding="utf-8")
        (output / "payload" / "extra.txt").write_text("not declared", encoding="utf-8")

        report = verify_capsule(output)
        kinds = {issue["kind"] for issue in report["issues"]}

        self.assertEqual(report["result"], "invalid")
        self.assertIn("missing", kinds)
        self.assertIn("altered", kinds)
        self.assertIn("undeclared", kinds)
        self.assertIn("altered.txt", report["checked"]["paths"])
        self.assertIn(
            {"path": "missing.txt", "reason": "missing"},
            report["unchecked"],
        )

    def test_unknown_manifest_fields_are_reported_not_ignored(self) -> None:
        (self.source / "item.txt").write_text("content", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        output = self.root / "package"
        create_capsule(self.source, output, self.selection)

        manifest_path = output / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["profile"] = {"name": "unimplemented"}
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        report = verify_capsule(output)
        self.assertEqual(report["result"], "invalid")
        self.assertIn(
            "unsupported_manifest_field",
            {issue["kind"] for issue in report["issues"]},
        )

    def test_unknown_entry_fields_are_reported_not_ignored(self) -> None:
        (self.source / "item.txt").write_text("content", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        output = self.root / "package"
        create_capsule(self.source, output, self.selection)

        manifest_path = output / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["entries"][0]["mime_type"] = "text/plain"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        report = verify_capsule(output)
        self.assertEqual(report["result"], "invalid")
        self.assertIn(
            "unsupported_entry_field",
            {issue["kind"] for issue in report["issues"]},
        )

    def test_unknown_root_items_are_reported_as_unsupported(self) -> None:
        (self.source / "item.txt").write_text("content", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        output = self.root / "package"
        create_capsule(self.source, output, self.selection)
        (output / "receipt.json").write_text("{}", encoding="utf-8")

        report = verify_capsule(output)
        self.assertIn(
            "unsupported_root_entry",
            {issue["kind"] for issue in report["issues"]},
        )

    def test_declared_empty_directory_cannot_have_declared_descendants(self) -> None:
        package = self.root / "manual-package"
        payload = package / "payload"
        (payload / "empty").mkdir(parents=True)
        (payload / "empty" / "child.txt").write_text("x", encoding="utf-8")
        manifest = {
            "entries": [
                {"path": "empty", "type": "directory"},
                {
                    "path": "empty/child.txt",
                    "type": "file",
                    "size_bytes": 1,
                    "sha256": "2d711642b726b04401627ca9fbac32f5c8530fb1903cc4db02258717921a4881",
                },
            ]
        }
        (package / "manifest.json").write_text(
            json.dumps(manifest), encoding="utf-8"
        )

        report = verify_capsule(package)
        self.assertIn(
            "declaration_type_conflict",
            {issue["kind"] for issue in report["issues"]},
        )

    def test_invalid_file_declaration_remains_visible_as_unchecked(self) -> None:
        package = self.root / "manual-package"
        payload = package / "payload"
        payload.mkdir(parents=True)
        (payload / "item.txt").write_text("content", encoding="utf-8")
        manifest = {
            "entries": [
                {
                    "path": "item.txt",
                    "type": "file",
                    "size_bytes": "unknown",
                    "sha256": "invalid",
                }
            ]
        }
        (package / "manifest.json").write_text(
            json.dumps(manifest), encoding="utf-8"
        )

        report = verify_capsule(package)
        self.assertEqual(report["declared"]["files"], 1)
        self.assertIn("item.txt", report["declared"]["paths"])
        self.assertIn(
            {"path": "item.txt", "reason": "invalid-declaration"},
            report["unchecked"],
        )
        self.assertNotIn(
            "undeclared",
            {issue["kind"] for issue in report["issues"]},
        )

    def test_manifest_case_colliding_parent_paths_are_reported(self) -> None:
        package = self.root / "manual-package"
        payload = package / "payload"
        (payload / "Folder").mkdir(parents=True)
        (payload / "folder").mkdir(parents=True)
        (payload / "Folder" / "one.txt").write_text("one", encoding="utf-8")
        (payload / "folder" / "two.txt").write_text("two", encoding="utf-8")
        manifest = {
            "entries": [
                {
                    "path": "Folder/one.txt",
                    "type": "file",
                    "size_bytes": 3,
                    "sha256": "7692c3ad3540bb803c020b3aee66cd8887123234ea0c6e7143c0add73ff431ed",
                },
                {
                    "path": "folder/two.txt",
                    "type": "file",
                    "size_bytes": 3,
                    "sha256": "3fc4ccfe745870e2c0d99f71f30ff0656c8dedd41cc1d7d3d376b0dbe685e2f3",
                },
            ]
        }
        (package / "manifest.json").write_text(
            json.dumps(manifest), encoding="utf-8"
        )

        report = verify_capsule(package)
        self.assertIn(
            "path_collision",
            {issue["kind"] for issue in report["issues"]},
        )

    def test_manifest_path_traversal_is_reported(self) -> None:
        (self.source / "item.txt").write_text("safe", encoding="utf-8")
        plan = self.make_plan()
        self.approve_plan(plan)
        output = self.root / "package"
        create_capsule(self.source, output, self.selection)

        manifest_path = output / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["entries"][0]["path"] = "../outside.txt"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        report = verify_capsule(output)
        self.assertIn(
            "unsupported_path",
            {issue["kind"] for issue in report["issues"]},
        )

    def test_case_colliding_source_names_are_rejected(self) -> None:
        upper = self.source / "Readme.txt"
        lower = self.source / "readme.txt"
        upper.write_text("upper", encoding="utf-8")
        try:
            lower.write_text("lower", encoding="utf-8")
        except OSError:
            self.skipTest("filesystem does not allow case-distinct file names")
        if not lower.exists() or upper.samefile(lower):
            self.skipTest("filesystem normalizes case-distinct file names")

        with self.assertRaisesRegex(CapsuleError, "collision"):
            create_selection_plan(self.source, self.selection)

    def test_case_colliding_parent_directories_are_rejected(self) -> None:
        upper_directory = self.source / "CaseDir"
        lower_directory = self.source / "casedir"
        upper_directory.mkdir()
        try:
            lower_directory.mkdir()
        except OSError:
            self.skipTest("filesystem does not allow case-distinct directory names")
        if not lower_directory.exists() or upper_directory.samefile(lower_directory):
            self.skipTest("filesystem normalizes case-distinct directory names")
        (upper_directory / "A.txt").write_text("upper", encoding="utf-8")
        (lower_directory / "B.txt").write_text("lower", encoding="utf-8")

        with self.assertRaisesRegex(CapsuleError, "collision"):
            create_selection_plan(self.source, self.selection)

    def test_nonportable_reserved_and_normalization_names_are_rejected(self) -> None:
        from n_capsule import _validate_portable_path

        for path in ("CON.txt", "folder/trailing.", "folder/trailing ", "C:/drive.txt", "folder\\name.txt", "e\u0301.txt"):
            with self.subTest(path=path):
                with self.assertRaises(CapsuleError):
                    _validate_portable_path(path)

    def test_symbolic_links_in_source_are_rejected(self) -> None:
        target = self.root / "outside.txt"
        target.write_text("outside", encoding="utf-8")
        try:
            os.symlink(target, self.source / "linked.txt")
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links are unavailable in this environment")

        with self.assertRaises(CapsuleError):
            create_selection_plan(self.source, self.selection)


if __name__ == "__main__":
    unittest.main()
