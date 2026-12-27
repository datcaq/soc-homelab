"""Summarize a reviewed Wazuh export without retaining event messages."""
import argparse
import csv
import ipaddress
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path


def label(value):
    if not isinstance(value, str) or not value.strip() or not value.isprintable():
        raise ValueError("invalid label")
    return value.strip()


def normalize(event):
    if not isinstance(event, dict):
        raise ValueError
    if "_source" in event:
        event = event["_source"]
    rule = event["rule"]
    rid = str(rule["id"])
    level = rule["level"]
    if not re.fullmatch("[0-9]+", rid) or type(level) is not int or not 0 <= level <= 16:
        raise ValueError
    ts = datetime.fromisoformat(label(event["timestamp"]).replace("Z", "+00:00"))
    if ts.tzinfo is None:
        raise ValueError
    source = event.get("data", {}).get("srcip")
    groups = rule.get("groups", [])
    if not isinstance(groups, list):
        raise ValueError
    tags = set(map(label, groups))
    category = next((g for g in ("authentication_failed", "authentication_success",
                                 "sudo", "syscheck", "sysmon") if g in tags), "other")
    return dict(utc=ts.astimezone(timezone.utc).isoformat(),
                agent=label(event["agent"]["name"]), rule=rid, severity=level,
                category=category, source=str(ipaddress.ip_address(label(source))) if source else "")


def read(text):
    text = text.strip()
    if not text:
        return [], 0
    try:
        obj = json.loads(text)
        items = obj if isinstance(obj, list) else [obj]
    except ValueError:
        items = []
        for line in text.splitlines():
            if line.strip():
                try:
                    items.append(json.loads(line))
                except ValueError:
                    items.append(None)
    rows, bad = [], 0
    for item in items:
        try:
            rows.append(normalize(item))
        except (ValueError, KeyError, TypeError, AttributeError, OverflowError):
            bad += 1
    return rows, bad


def safe(value):
    return "'" + value if isinstance(value, str) and value.startswith(("=", "-", "+", "@")) else value


def export(rows, bad, folder):
    folder.mkdir(exist_ok=False, parents=True)
    with (folder / "alerts.csv").open("w", encoding="utf8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["utc", "agent", "rule", "severity", "category", "source"])
        for row in rows:
            writer.writerow(list(map(safe, row.values())))
    report = ["# Alert review", "", f"Valid {len(rows)} / Invalid {bad}"]
    for key in ("severity", "agent", "rule", "source", "category"):
        counts = Counter(str(row[key]) for row in rows if row[key] != "")
        report.extend(["", "## " + key.title(), "", "| Value | Events |", "|---|---:|"])
        for item, count in counts.most_common():
            clean = re.sub(r"([^\w.:-])", lambda m: f"&#{ord(m[0])};", item)
            report.append(f"| {clean} | {count} |")
    (folder / "summary.md").write_text("\n".join(report) + "\n", encoding="utf8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("new_directory", type=Path)
    args = parser.parse_args()
    try:
        rows, bad = read(args.input.read_text(encoding="utf-8-sig"))
        export(rows, bad, args.new_directory)
    except (OSError, UnicodeError, RecursionError) as exc:
        print(type(exc).__name__, file=sys.stderr)
        return 2
    print(f"REPORT_DONE valid={len(rows)} invalid={bad}")
    return int(bool(bad or not rows))


if __name__ == "__main__":
    sys.exit(main())
