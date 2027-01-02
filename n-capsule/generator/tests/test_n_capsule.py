from __future__ import annotations

import json
import os
import tempfile
import unittest
from pathlib import Path

from n_capsule import CapsuleError, create_capsule, verify_capsule


class NCapsuleGeneratorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.source = self.root / "source"
        self.source.mkdir()

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def test_create_and_verify_preserves_files_hidden_items_and_empty_directories(self) -> None:
        (self.source / "notes").mkdir()
        (self.source / "empty-directory").mkdir()
        (self.source / "notes" / "readme.md").write_bytes(b"# Original\n\x00bytes\n")
        (self.source / ".hidden").write_bytes(b"hidden payload")
        (self.source / "binary.bin").write_bytes(bytes(range(256)))

        output = self.root / "example.ncapsule"
        result = create_capsule(self.source, output)

        self.assertEqual(result, {"files": 3, "directories": 2})
        self.assertEqual(
            (output / "payload" / "notes" / "readme.md").read_bytes(),
            b"# Original\n\x00bytes\n",
        )
        self.assertEqual((output / "payload" / ".hidden").read_bytes(), b"hidden payload")
        self.assertTrue((output / "payload" / "empty-directory").is_dir())

        manifest = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["format"], "n-capsule")
        self.assertEqual(manifest["format_version"], "0.1.0-draft")
        self.assertEqual(
            verify_capsule(output),
            {"files": 3, "directories": 2},
        )

    def test_manifest_is_deterministic_for_same_source_tree(self) -> None:
        (self.source / "a.txt").write_text("alpha", encoding="utf-8")
        first = self.root / "first.ncapsule"
        second = self.root / "second.ncapsule"

        create_capsule(self.source, first)
        create_capsule(self.source, second)

        self.assertEqual(
            (first / "manifest.json").read_bytes(),
            (second / "manifest.json").read_bytes(),
        )

    def test_existing_output_is_never_overwritten(self) -> None:
        (self.source / "a.txt").write_text("source", encoding="utf-8")
        output = self.root / "existing.ncapsule"
        output.mkdir()
        marker = output / "keep.txt"
        marker.write_text("keep", encoding="utf-8")

        with self.assertRaises(CapsuleError):
            create_capsule(self.source, output)

        self.assertEqual(marker.read_text(encoding="utf-8"), "keep")

    def test_source_and_output_must_not_overlap(self) -> None:
        with self.assertRaises(CapsuleError):
            create_capsule(self.source, self.source / "nested-output")

    def test_dangling_output_symlink_is_rejected(self) -> None:
        output = self.root / "dangling-output"
        target = self.root / "missing-target"

        try:
            os.symlink(target, output)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links are unavailable in this environment")

        with self.assertRaises(CapsuleError):
            create_capsule(self.source, output)

        self.assertTrue(output.is_symlink())

    def test_verification_detects_payload_modification(self) -> None:
        (self.source / "a.txt").write_text("original", encoding="utf-8")
        output = self.root / "modified.ncapsule"
        create_capsule(self.source, output)

        (output / "payload" / "a.txt").write_text("modified", encoding="utf-8")
        with self.assertRaises(CapsuleError):
            verify_capsule(output)

    def test_verification_detects_unlisted_payload_files(self) -> None:
        (self.source / "a.txt").write_text("original", encoding="utf-8")
        output = self.root / "extra.ncapsule"
        create_capsule(self.source, output)

        (output / "payload" / "extra.txt").write_text("unlisted", encoding="utf-8")
        with self.assertRaises(CapsuleError):
            verify_capsule(output)

    def test_symbolic_links_are_rejected(self) -> None:
        target = self.root / "outside.txt"
        target.write_text("outside", encoding="utf-8")
        link = self.source / "linked.txt"

        try:
            os.symlink(target, link)
        except (OSError, NotImplementedError):
            self.skipTest("symbolic links are unavailable in this environment")

        with self.assertRaises(CapsuleError):
            create_capsule(self.source, self.root / "symlink.ncapsule")

    def test_manifest_path_traversal_is_rejected(self) -> None:
        (self.source / "a.txt").write_text("safe", encoding="utf-8")
        output = self.root / "unsafe-manifest.ncapsule"
        create_capsule(self.source, output)

        manifest_path = output / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["entries"][0]["path"] = "../outside.txt"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

        with self.assertRaises(CapsuleError):
            verify_capsule(output)


if __name__ == "__main__":
    unittest.main()
