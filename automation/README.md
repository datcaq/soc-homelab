# Offline alert review

From the repository root with Python 3.11+ run

    python automation/report.py automation/sample.jsonl automation/generated/demo
    python -m unittest discover -s automation -v

### Historical replay

Run `python automation/report.py automation/ev-lin.json automation/generated/replay` from the root. The [reviewed input](ev-lin.json) is one historical indexed login. Only agent name, timestamp and rule ID, level and groups were retained. Compare the [CSV](ev-lin-report/alerts.csv) and [summary](ev-lin-report/summary.md). No source address was supplied. The integration test adds a malformed line only in a disposable copy.

### Synthetic exercise

Compare with [the expected summary](example/summary.md) and [CSV](example/alerts.csv). The sample is synthetic. Repeated alerts count twice. T-06 adds a malformed line. Exit 0 means clean nonempty input, 1 means invalid rows or no usable data, 2 means a file or CLI error. Choose a new output directory. A failed write can leave partial files.

Use small reviewed UTF-8 exports outside Git. Input is one alert, an array, or one record per line, optionally wrapped in _source. Requires a timestamp with offset, agent.name, numeric rule.id and integer rule.level 0–16. Optional fields are rule.groups and data.srcip. The first recognized group determines category. Missing IPs are omitted from source counts. The parser loads the file into memory and counts malformed lines individually in line mode. Reports retain agent names and IPs. Review before sharing.
