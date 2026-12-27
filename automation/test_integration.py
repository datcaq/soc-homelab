"""Replay the reviewed historical extract, never a live Indexer connection."""
import csv
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
from uuid import uuid4


class HistoricalReplay(unittest.TestCase):
    def test_cli(self):
        home = Path(__file__).resolve().parent
        src = home / "ev-lin.json"
        scratch = home / "generated" / uuid4().hex
        scratch.mkdir(parents=True)
        self.addCleanup(shutil.rmtree, scratch)

        def execute(file, folder):
            return subprocess.run([sys.executable, str(home / "report.py"), str(file),
                                   str(folder)], capture_output=True, text=True)

        output = scratch / "report"
        self.assertEqual(execute(src, output).returncode, 0)
        for name in ("alerts.csv", "summary.md"):
            self.assertEqual((output / name).read_text(encoding="utf8"),
                             (home / "ev-lin-report" / name).read_text(encoding="utf8"))
        with (output / "alerts.csv").open(encoding="utf8") as stream:
            event, = csv.DictReader(stream)
        self.assertEqual(event["utc"], "2026-12-04T06:55:44.909000+00:00")
        self.assertEqual((event["agent"], event["rule"], event["severity"]),
                         ("LIN-ENDPOINT", "5715", "3"))
        mixed = scratch / "mixed.jsonl"
        mixed.write_text(json.dumps(json.loads(src.read_text())) + "\n{broken\n")
        result = execute(mixed, scratch / "partial")
        self.assertEqual(result.returncode, 1)
        self.assertIn("valid=1 invalid=1", result.stdout)
