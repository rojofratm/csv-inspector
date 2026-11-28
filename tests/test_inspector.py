import tempfile
import unittest
from pathlib import Path
from csv_inspector import inspect_csv

class InspectorTests(unittest.TestCase):
    def inspect(self, data, delimiter=","):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.csv"
            path.write_text(data, encoding="utf-8")
            return inspect_csv(path, delimiter)

    def test_quality_checks(self):
        report = self.inspect("a,b\n1,2\n1,2\n3,\n4\n")
        self.assertEqual(report["rows"], 4)
        self.assertEqual(report["duplicate_rows"], 1)
        self.assertEqual(report["malformed_rows"], 1)
        self.assertEqual(report["missing_values"][1]["count"], 1)

    def test_duplicate_headers(self):
        self.assertEqual(self.inspect("a;a\n1;2\n", ";")["duplicate_headers"], ["a"])

    def test_empty_file(self):
        with self.assertRaises(ValueError):
            self.inspect("")
