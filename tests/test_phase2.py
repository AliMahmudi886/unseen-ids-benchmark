import hashlib
from dataclasses import replace
from pathlib import Path
import tempfile
import unittest

from unseen_ids.provenance import inventory
from unseen_ids.splits import Assignment, Role, validate_fold


class InventoryTests(unittest.TestCase):
    def test_hash_and_path(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "sub").mkdir()
            (root / "sub" / "fixture.bin").write_bytes(b"synthetic")
            self.assertEqual(inventory(root), [{
                "path": "sub/fixture.bin",
                "bytes": 9,
                "sha256": hashlib.sha256(b"synthetic").hexdigest(),
            }])

    def test_partial_browser_download_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "Unconfirmed.CRDOWNLOAD").write_bytes(b"synthetic")
            with self.assertRaisesRegex(ValueError, "incomplete download"):
                inventory(root)

    def test_empty_release_is_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaisesRegex(ValueError, "no files"):
                inventory(Path(directory))


class FoldTests(unittest.TestCase):
    def setUp(self):
        self.rows = [
            Assignment("source", role, str(i), "known", role)
            for i, role in enumerate(Role) if role != Role.TEST
        ] + [Assignment("target", "capture", "x", "novel", Role.TEST)]

    def validate(self):
        validate_fold(self.rows, held_out_family="novel", target_domain="target")

    def test_joint_holdout(self):
        self.validate()

    def test_target_during_calibration(self):
        self.rows[3] = replace(self.rows[3], domain="target")
        with self.assertRaisesRegex(ValueError, "source role"):
            self.validate()

    def test_unknown_family_during_selection(self):
        self.rows[1] = replace(self.rows[1], family="novel")
        with self.assertRaisesRegex(ValueError, "source role"):
            self.validate()

    def test_group_leakage(self):
        self.rows[1] = replace(self.rows[1], group=self.rows[0].group)
        with self.assertRaisesRegex(ValueError, "group spans"):
            self.validate()

    def test_cross_domain_duplicates(self):
        self.rows[0] = replace(self.rows[0], duplicate_cluster="dupe")
        self.rows[-1] = replace(self.rows[-1], duplicate_cluster="dupe")
        with self.assertRaisesRegex(ValueError, "duplicate cluster"):
            self.validate()

    def test_requires_joint_holdout(self):
        self.rows[-1] = replace(self.rows[-1], family="known")
        self.rows.append(Assignment("source", "test", "y", "novel", Role.TEST))
        with self.assertRaisesRegex(ValueError, "absent from evaluation target"):
            self.validate()


if __name__ == "__main__":
    unittest.main()
