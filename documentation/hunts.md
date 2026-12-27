# Hunt workbook

Use Dashboard Discover with wazuh-alerts-4.x-* and Lucene syntax. Select the matching HUNT ID and apply its time range. HUNT-001 through HUNT-004 were saved as Lucene queries in [the dashboard bundle](soc-monitoring.ndjson). These are scoped searches. The four Linux filters were run as query_string filters on the Indexer with exact total counts and UTC ranges. No failed shards or timeouts were reported. Relative ranges use the Indexer clock near the Manager reading 2026-12-27T14:49:57Z, before the new rules were loaded.

| Hunt | Range | Exact hits | Observation |
|---|---|---:|---|
| 001 | Dec 4 2026 06:50–07:01 UTC | 1 | LIN-ENDPOINT 5715 level 3 at 06:55:44.909Z |
| 002 | prior 24 hours | 0 | No matching indexed privilege alerts |
| 003 | prior 7 days | 0 | No matching indexed identity alerts |
| 004 | prior 48 hours | 0 | No matching indexed changes on the two paths |
| 005 | pending | — | No Windows telemetry |

The extra 30-minute authentication search returned one LIN-ENDPOINT 5715 at 14:46:15.366Z. Empty results do not prove source coverage or absence of activity. The live field capabilities reported timestamp as date, rule.level as long and all Linux keyword fields below as keyword.

In Dev Tools inspect the actual mapping before execution.

    GET wazuh-alerts-4.x-*/_field_caps?fields=timestamp,agent.name,rule.id,rule.groups,data.srcip,data.dstuser,data.command,syscheck.path,data.win.system.eventID,data.win.eventdata.image

The [4.14.11 template](https://github.com/wazuh/wazuh/blob/v4.14.11/extensions/elasticsearch/7.x/wazuh-template.json) declares timestamp as date and the listed Linux fields as keywords. Only timestamp, agent.name, rule.id, rule.level and rule.groups were directly observed in the sanitized alert. Check field presence per document. If an index is absent, a field is unmapped or a rule suppresses low-level activity, report incomplete coverage. Do not treat zero alerts as zero source events.

### HUNT-001 · Unexpected authentication sequence

    agent.name:"LIN-ENDPOINT" AND rule.id:("5715" OR "5716" OR "5760" OR "5763")

Hypothesis: a successful login followed a failure cluster. Inspect sshd alerts from 2026-12-04 06:50–07:01 UTC. Sort by timestamp and partition by data.srcip and data.dstuser. Apply DET-003 and reconcile against the guest journal. Expect a common identity and ordered outcomes. A retried key may be benign. EV-LIN confirms one success only. No burst conclusion.

### HUNT-002 · Privileged commands outside maintenance

    agent.name:"LIN-ENDPOINT" AND rule.id:("5402" OR "110641" OR "110642")

Inspect sudo alerts over 24 h. Pivot from login to data.command and compare the actor and target in the source journal to a ticket. Look for editor or account binaries after a new login. Approved maintenance may explain them. Custom IDs were installed after this query. No matching alert in the tested window.

### HUNT-003 · Unexpected provisioning

    agent.name:"LIN-ENDPOINT" AND rule.id:("5901" OR "5902" OR "110642")

Review 7 days of syslog and sudo. Align timestamp and account from source with the invoking session and membership history. A newly created identity without approval merits escalation. Package installs can add service users. No matching alert in the tested window.

### HUNT-004 · Sensitive configuration drift

    agent.name:"LIN-ENDPOINT" AND rule.id:("550" OR "553" OR "554") AND syscheck.path:("/etc/sudoers" OR "/etc/ssh/sshd_config")

Review 48 h of FIM. Group by syscheck.path, reconstruct event order, compare protected baseline hashes and correlate with sudo. An unexplained replacement deserves investigation. Package upgrades and atomic saves can produce several changes. No matching alert in the tested window.

### HUNT-005 · Unusual process context (prepared only)

    agent.name:"WIN-ENDPOINT"

After Windows enrollment select the first 24 h of Sysmon Operational alerts. Inspect the actual mapping for Event ID, image, parent and user before adding a process filter. Narrow to ID 1 and compare the parent of whoami.exe or hostname.exe to the approved interactive session. Inventory tools may run either. Expect a matching local process event and indexed document only where alert policy emits it. Windows fields are intentionally unbound until observed. BLOCKED.
