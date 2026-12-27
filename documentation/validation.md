# Evidence and release matrix

Historical checks below are scoped to the recorded sessions. LIVE VALIDATED does not assert continuous availability. Synthetic tests use Python 3.13 and no network.

| Area | Status | Evidence or next gate |
|---|---|---|
| T-01 topology and isolation | LIVE VALIDATED | Linux VMnet1 checks recorded no IPv4/IPv6 default route and forwarding off. No Windows post-maintenance assertion |
| T-02 SIEM | LIVE VALIDATED | Four units active, green single-node Indexer, Filebeat TLS, Dashboard login over loopback tunnel, GET /manager/status 200 in 74 ms, error 0. API TLS identity limitation still open |
| T-02 Linux delivery | LIVE VALIDATED | EV-LIN below, 1514 restricted on ens160 and temporary 1515 closed |
| Windows servicing and delivery | BLOCKED | Desktop license warning, no current elevated result. No accepted snapshot, Windows agent, Sysmon or indexed events |
| T-03 Linux extensions | FIXTURE VALIDATED | DET-001 through 006 local controls. Real success only. Original UC-01 through UC-06 acceptance remains open |
| T-04 local rules | LIVE VALIDATED | Manager logtest and deployment passed. Endpoint triggers NOT TESTED. See [engine results](../detections/README.md) |
| Hunts | LIVE VALIDATED | [Four Linux queries](hunts.md) executed on the Indexer. Windows NOT TESTED |
| T-05 case review | DOCUMENTED | IR-001 actual source pair, IR-002 and IR-003 tabletop. Independent replay pending |
| T-06 reporter | FIXTURE VALIDATED | Five unittest methods passed including mixed 3 valid / 1 malformed, two rule IDs, no overwrite and spreadsheet quoting |
| T-07 publication | LIVE VALIDATED | [v1.0.0](https://github.com/datcaq/soc-homelab/releases/tag/v1.0.0) points to 78389f2. All 47 published files matched the release tree. The public ZIP matched the local SHA-256. |
| Simulation and restore | NOT TESTED | No attack exercise or snapshot revert |

### EV-LIN · sanitized verification extract

Source: private manager verification transcript and operator journal confirmation. No username, client key or raw message is retained here.

| UTC on 2026-12-04 | Observation |
|---|---|
| 06:55:42 | Accepted public key on LIN-ENDPOINT |
| 06:55:44.909 | Indexed agent.name LIN-ENDPOINT, rule.id 5715, level 3, groups syslog / sshd / authentication_success |

Manager verification reported Active, UFW active with 1514/tcp from the Linux lease only and enrollment access closed. Reproduce with a normal approved SSH session, record journal UTC privately and run HUNT-001 around that login. Compare identity and time before attribution.

### Integration review

One historical indexed document was extracted from the private EV-LIN transcript using an exact field and value check. [CSV](../automation/ev-lin-report/alerts.csv) and [Markdown](../automation/ev-lin-report/summary.md) both show one level 3 alert. Normalizing the offset preserved 06:55:44.909 UTC. A mixed copy produced one valid and one invalid record with exit 1. Five reporter tests and three detection tests passed. This exercises the export path from a saved result, not a new Indexer query.

EV-LIN-02 · The authenticated Manager session reported all four units active, agent 001 Active and UFW active with TCP 1514 on ens160 restricted to the Linux lease. No explicit allow for 1515 appeared. The Indexer returned a new 5715 level 3 at 2026-12-27T14:46:15.366Z within the 30-minute login window. The endpoint command reported UTC 14:46:20. A later read of the Linux SSH journal confirmed Accepted publickey at 14:46:18 UTC. The alert precedes that time by 2.634 seconds. Correlation is by session window and endpoint, without an exact event identifier. Check clock alignment before precise timeline work. Do not interpret this difference as ingestion latency.

A loopback-only SSH listener at 127.0.0.1:8443 served the Wazuh login page to the browser. A subsequent authenticated browser session rendered all six panels. Windows curl reported CRYPT_E_NO_REVOCATION_CHECK. No TLS bypass was used.

All seven entries of the private VMware network backup matched their recorded SHA-256 values. This checks stored file integrity only. Full powered-off guest backups, installer validation and a recovery exercise are outstanding. The vendor download portal returned HTTP 403 to the automated request.

### Closure checks

Sanitized output from the post-restart checks, with the address field omitted. The full private transcripts remain outside the repository.

~~~text
wazuh-manager active
wazuh-indexer active
wazuh-dashboard active
filebeat active
ID: 001, Name: LIN-ENDPOINT, Active
DEPLOYED_65
~~~

### SOC Monitoring

The authenticated agent list showed LIN-ENDPOINT (001) Active. The Dashboard endpoint table measures indexed alerts, not heartbeat state. Saved Objects imported four Lucene queries, six visualizations and one dashboard. The first rendering failed on missing panel version metadata. After repairing the dashboard object, the saved view rendered on desktop and narrow layouts. The [portable bundle](soc-monitoring.ndjson) includes the corrected metadata. A separate clean-instance restore was not tested.

[Actual dashboard capture](soc-monitoring.jpg) · Saved range 2026-12-04 00:00 to 2026-12-28 00:00 UTC. The browser shows UTC+07. These dates follow the lab index clock. The screenshot excludes the account toolbar and raw events.

| Panel | Observation |
|---|---|
| Indexed endpoint alerts | LIN-ENDPOINT, 307 |
| Severity | Wazuh levels 3, 7, 4 and 5 appeared |
| SSH authentication | 4 matches for rule ID 5715 |
| Top rules | PAM session closed (7) and opened (6) led the description buckets |
| Privileged activity | 2 matches for 5402. No 110641 or 110642 bucket |
| File integrity | No matching add, modify or delete alerts for the two selected paths |

Description buckets and rule IDs are separate aggregations. The SSH description bucket showed 3 while the rule-ID bucket showed 4. Use the ID panel for ID counts. The [earlier hunt results](hunts.md) cover different intervals. Empty panels do not prove source coverage.

### Authentication boundary

The host OpenSSH agent used manual startup. Both distinct lab identities worked in new batch-mode SSH sessions with pinned host verification, agent forwarding disabled and public identity files. Both noninteractive sudo checks required separate authentication. There was no sudoers change. Group reviewed privileged tasks into one terminal session. Do not share the agent socket or use an unrestricted passwordless interpreter. Unload the individual identities after use. The agent can retain encrypted keys beyond a login session.

### Safety gate

Workstation 17.6.2 remains a host exposure even with guest isolation. Before any simulation review current Broadcom advisories and fixed releases, obtain approval, back up VM files and network settings offline, verify restore in isolation, patch in a maintenance window and test legacy compatibility without hardware upgrades. Validate host protections, guest patch levels, disconnected NAT, no bridging and rollback. Require separate written exercise scope and authorization. Keep deferred Ubuntu package status and long-term Windows time stability open.
