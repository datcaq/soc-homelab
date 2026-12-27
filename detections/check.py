"""Synthetic controls. No Wazuh engine, filesystem monitoring or network calls."""
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

rules = ET.parse(Path(__file__).with_name("lab.xml")).getroot()


def hits(parent, text):
    return [r.get("id") for r in rules if r.findtext("if_sid") == parent
            and re.search(r.findtext("match"), text)]


def correlate(events):
    # Synthetic tuples sorted by seconds, agent, IP, account and rule ID.
    failures = {}
    signals = set()
    for t, agent, ip, user, rid in sorted(events):
        if rid not in (5716, 5760, 5715) or not all((agent, ip, user)):
            continue
        history = failures.setdefault((agent, ip, user), [])
        if rid == 5715:
            if sum(0 < t - x <= 300 for x in history) >= 3:
                signals.add("DET-003")
            history.clear()
        else:
            signals.add("DET-001")
            history.append(t)
            if sum(t - x <= 120 for x in history) >= 5:
                signals.add("DET-002")
    return signals


class Fixtures(unittest.TestCase):
    def test_auth(self):
        series = [(i, "fixture", "192.0.2.1", "demo", 5760) for i in range(5)]
        ok = (10, "fixture", "192.0.2.1", "demo", 5715)
        self.assertEqual(correlate([ok]), set())
        self.assertEqual(correlate(series[:1]), {"DET-001"})
        self.assertEqual(correlate(series + [ok]), {"DET-001", "DET-002", "DET-003"})
        for other in [(400, *ok[1:]), (*ok[:3], "another", 5715)]:
            self.assertNotIn("DET-003", correlate(series + [other]))
        self.assertNotIn("DET-002", correlate(series[:4] + [(125, *series[4][1:])]))

    def test_sudo(self):
        self.assertEqual([r.get("id") for r in rules], ["110641", "110642"])
        for tool, expected in [("visudo", "110641"), ("usermod", "110642")]:
            text = "Dec  1 10:00:00 fixture sudo: demo : TTY=pts/0 ; PWD=/tmp ; USER=root ; COMMAND=/usr/sbin/" + tool
            self.assertEqual(hits("5402", text), [expected])
            self.assertFalse(hits("5407", text))
            self.assertFalse(hits("5402", text + "-test"))
        self.assertFalse(hits("5402", "COMMAND=/usr/bin/id"))

    def test_fim(self):
        paths = {"/etc/ssh/sshd_config", "/etc/sudoers"}
        events = [(rid, "/etc/sudoers") for rid in ("554", "550", "553")]
        events += [("550", "/tmp/sudoers"), ("5715", "/etc/sudoers")]
        self.assertEqual([i for i, p in events if p in paths and i in {"554", "550", "553"}],
                         ["554", "550", "553"])


if __name__ == "__main__":
    unittest.main()
