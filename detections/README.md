# Linux detection catalogue

The six additions below extend the original UC matrix. All require timestamp, agent.name and rule.id. Levels are Wazuh levels for single alerts and analyst priorities for sequences. ATT&CK references are hypotheses. Use [the fixture tests](check.py) with Python 3.11+. Tests are timeless synthetic records in memory. There is no live traffic or cleanup.

| ID and objective | Source, fields and logic | Priority and hypothesis | Benign explanation, triage and blind spot | Positive / negative control |
|---|---|---|---|---|
| DET-001 Identify a rejected SSH login | sshd authentication, 5716 or 5760, data.srcip and data.dstuser | 5, possible T1110 in context | Check alias, client and key rotation against journal. Missing identity excludes correlation | one rejection / 5715 only |
| DET-002 Identify a burst | Same source, group by endpoint, IP and user, five rejects in 120 s since last success | high, T1110 | Check automation retries and shared IPs. Compare users. Sparse retries evade window | five in 4 s / fifth after 125 s |
| DET-003 Identify a successful retry | SSH 5715 after three rejects within 300 s on same tuple since last success | high, possible T1078 | Verify approved session and subsequent sudo. Correcting a key can explain the sequence. Equal timestamps ambiguous | five then success / different user or late success |
| DET-004 Review privileged editor use | sudo root 5402 with raw COMMAND matching 110641 | 8, T1548.003 | Compare editor arguments with ticket and FIM. Routine policy review is common. Invocation does not prove write | visudo / id |
| DET-005 Monitor account or group administration | sudo root 5402 with COMMAND matching 110642. Pivot to syslog 5901 group or 5902 user creation | 9, possible T1098 or T1136.001 | Verify approver, actor and membership diff. Provisioning is common. Direct root and other binaries excluded | usermod / similarly named binary or other parent |
| DET-006 Identify sensitive file changes | FIM syscheck.path exact /etc/sudoers or /etc/ssh/sshd_config and 554 add, 550 modify, 553 delete | 5 or 7, configuration drift | Compare owner, hash, change window and packages. Coverage depends on agent paths. No proof of actor | ordered add, modify, delete / unrelated path |

All six control pairs passed the local model. Only the SSH success building block has [live evidence](../documentation/validation.md). DET-002 deliberately uses a per-account threshold different from upstream 5763 (5760, same source IP, frequency 8, 120 s). DET-002 and DET-003 are investigation logic, not installed correlations.

## Manager engine evidence

The preflight checked the configured rule directories for ID collisions and local overlap. Existing rules and ossec.conf were copied to private root storage before adding soc_lab_65.xml. The default rules were untouched. The first probe returned 5403 (first sudo observation). A parser defect initially confused hostname with decoder name. The corrected parser anchored the name field. The same-session sequence below passed using decoder sudo. Each row used the synthetic prefix in check.py with the listed COMMAND value.

| Input | Expected ID / level | Actual ID / level |
|---|---|---|
| /usr/bin/id warm-up | 5403 / 4 for first observation or 5402 / 3 if known | 5403 / 4 |
| /usr/sbin/visudo | 110641 / 8 | 110641 / 8 |
| /usr/sbin/usermod | 110642 / 9 | 110642 / 9 |
| /usr/bin/id | 5402 / 3 | 5402 / 3 |
| /usr/sbin/usermod-test | 5402 / 3 | 5402 / 3 |

The analysis daemon configuration test succeeded before restart. All four services and the Linux agent returned active after restart. No privileged editor or account modification was executed on the endpoint. First-use precedence can mask a child of 5402. First-use coverage is not claimed.

## Rule release gate

Reviewed [4.14.11 upstream](https://github.com/wazuh/wazuh/tree/v4.14.11/ruleset/rules) files 0095-sshd, 0020-syslog and 0015-ossec. The two local IDs are in the 100000–120000 range. Parent 5402 covers root commands generally. The child rules separate editor review from identity changes. Python checks XML and a compatible regex subset with assumed parent. It cannot establish decoder selection, sibling precedence or PCRE2 behavior.

1. On SOC-SRV inspect all loaded rule directories and excludes. Search for both IDs and overlapping children of 5402. Stop on collisions. Record versions and UTC window.
2. Back up the current rules directory and ossec.conf to root-only storage outside the load path. Verify the backup. Install lab.xml only into a new file in the configured local rule directory with root:wazuh ownership and mode 0640.
3. Run sudo /var/ossec/bin/wazuh-analysisd -t and a fresh sudo /var/ossec/bin/wazuh-logtest session. Paste the synthetic sudo strings in check.py with each tool substituted, then id and the suffixed controls. Inspect decoding and final rule IDs. Require both intended children and no child on controls. Never execute the sample commands.
4. Only after validation restart wazuh-manager, check status and agent delivery. On failure withdraw only the added file, restore changed originals from backup, retest and verify service health. Record raw results privately. Confirm negative input arrival and absence of target alerts for five minutes before claiming a live negative.
