from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from unseen_ids.schema import inspect_csv


class SchemaTests(unittest.TestCase):
    def inspect(self, payload, **kwargs):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.csv"
            path.write_bytes(payload)
            return inspect_csv(path, **kwargs)

    def test_reports_missingness_without_values(self):
        self.assertEqual(self.inspect(b'a,b\n"one,two",\n,three\n'), {
            "rows": 2, "columns": ["a", "b"], "empty_cells": {"a": 1, "b": 1},
        })

    def test_headerless_counts_first_record(self):
        self.assertEqual(self.inspect(b'a,b\n', headerless=("x", "y"))["rows"], 1)

    def test_ragged_input_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "physical line 2"):
            self.inspect(b'a,b\n1\n')
