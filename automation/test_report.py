import json
from uuid import uuid4
import shutil
import unittest
from pathlib import Path
from report import export, read

sample = Path(__file__).with_name("sample.jsonl").read_text()
record = json.loads(sample.splitlines()[0])


class ReportTests(unittest.TestCase):
    def test_t06(self):
        rows, errors = read(sample + "{broken")
        self.assertEqual((len(rows), errors, len({r["rule"] for r in rows})), (3, 1, 2))
        self.assertEqual(rows[0]["utc"], "2026-01-01T17:00:00+00:00")
        self.assertEqual(rows[0]["category"], "authentication_success")

    def test_empty(self):
        self.assertEqual(read(" "), ([], 0))

    def test_invalid(self):
        for change in [{k: None} for k in record] + [
                {"timestamp": "2020-01-01"}, {"data": {"srcip": "abc"}},
                {"rule": {"level": True, "id": "1"}}]:
            self.assertEqual(read(json.dumps(record | change)), ([], 1))
        self.assertEqual(read("{}"), ([], 1))

    def test_safe_output(self):
        row = record | {"agent": {"name": "=1|<x>"}, "data": {"srcip": "::1"}}
        rows, bad = read(json.dumps([{"_source": row}]))
        dest = Path.cwd() / ("report-test-" + uuid4().hex)
        try:
            export(rows, bad, dest)
            self.assertIn("'=1|<x>", (dest / "alerts.csv").read_text())
            self.assertNotIn("<x>", (dest / "summary.md").read_text())
            with self.assertRaises(FileExistsError):
                export(rows, bad, dest)
        finally:
            if dest.exists():
                shutil.rmtree(dest)
