![SOC Home Lab — Security Operations and Detection Engineering. Blue Team Portfolio. Monitor, detect, investigate, automate.](assets/hero.svg)

![Wazuh 4.14.11 · Ubuntu 24.04 LTS · Python 3.11+](assets/stack.svg)

[Dashboard](#soc-monitoring-dashboard) · [Detections](#detection-engineering) · [Hunts](#threat-hunting) · [Cases](#incident-investigation) · [Run the demo](#quick-start) · [Release v1.0.0](https://github.com/datcaq/soc-homelab/releases/tag/v1.0.0)

# SOC Home Lab

**Can an analyst explain a successful SSH login from the original journal entry to the final verdict?** I built an isolated Linux monitoring lab to answer that question. I traced a public-key login to Wazuh rule 5715, tested two custom sudo rules on the Manager and built an offline Python tool to reproduce the alert report.

## Key achievements

![307 alerts in the recorded window, 6 detection use cases, 2 deployed custom rules, 4 live Linux hunts, 3 investigations and 8 of 8 tests passed.](assets/metrics.svg)

## SOC Monitoring Dashboard

[![Wazuh Dashboard showing LIN-ENDPOINT, 307 alerts, severity levels, four SSH successes, top rule descriptions, two sudo alerts and an empty FIM panel.](documentation/soc-monitoring.jpg)](documentation/soc-monitoring.jpg)

**307 indexed alerts** for LIN-ENDPOINT in the lab window from 4 Dec 00:00 to 28 Dec 00:00 UTC, 2026. The screenshot shows UTC+07. Multiple alerts can follow one action, so this count cannot measure attacks.

- **4** SSH successes matched 5715. **2** root sudo alerts matched the built-in rule 5402.
- The selected file integrity paths had no matching alerts. The agent list separately confirmed **001 · Active**.

[Full-size capture](documentation/soc-monitoring.jpg) · [Dashboard and four saved queries](documentation/soc-monitoring.ndjson) · [Validation notes](documentation/validation.md#soc-monitoring)

<details>
<summary>Import the six panels into Wazuh</summary>

In Dashboards Management → Saved objects → Import, select the NDJSON bundle and create new objects with unique IDs. Resolve the index pattern to `wazuh-alerts-*` or its local equivalent. Open **SOC Monitoring** and choose a range with local telemetry. The saved Lucene queries use LIN-ENDPOINT and the Discover time picker. The bundle contains configuration only.

</details>

## Architecture

![Windows host and VMware Workstation. Linux sends events through VMnet1 to SOC-SRV. Windows monitoring is planned. The Dashboard queries the Indexer and Manager. Python reads exports offline.](assets/architecture.svg)

Wazuh runs all-in-one on SOC-SRV. The agent sends events over TCP 1514 on VMnet1. UFW restricts the source address and the enrollment port closes after registration. The analyst uses a loopback SSH tunnel with pinned host keys and a verified Dashboard CA. NAT is reserved for maintenance.

<details>
<summary>Editable Mermaid topology and deployment notes</summary>

```mermaid
flowchart LR
  H[Windows analyst host .1]
  subgraph VMware Workstation
    V[VMnet1 host-only 192.168.175.0/24]
    L[LIN-ENDPOINT Ubuntu .135] -->|Agent TCP 1514| V
    W[WIN-ENDPOINT Windows 11 .136] -. planned .-> V
    subgraph SOC-SRV Ubuntu .134
      M[Wazuh Manager] --> B[Filebeat] --> I[Wazuh Indexer]
      D[Wazuh Dashboard] --> I
      D -->|API| M
    end
    V --> M
    V -->|SSH tunnel| D
  end
  H --> V
```

The diagram uses historical DHCP observations. Check leases before applying firewall rules. The deployment used VMware Workstation 17.6.2, Ubuntu Server 24.04 LTS and Filebeat 7.10.2. Use a patched hypervisor for a new build.

[System design](architecture/system-architecture.md) · [Network](architecture/network-design.md) · [Inventory](documentation/inventory.md) · [Wazuh deployment](documentation/setup/wazuh-deployment.md)

</details>

## Security monitoring workflow

![SSH journal to Agent, Manager rules, Filebeat and Indexer. Hunt in Dashboard, investigate the session, then export selected records for offline Python reporting.](assets/workflow.svg)

An analyst checks the journal against the indexed alert, then exports selected records for offline review. Python reads saved JSON or JSONL.

## Detection engineering

All six cases passed local positive and negative fixture checks. ATT&CK IDs describe investigation hypotheses. A rule match alone cannot establish malicious intent.

| Case | Signal or threshold | ATT&CK |
|---|---|---|
| DET-001 · SSH rejection | 5716 or 5760 | T1110 in context |
| DET-002 · Repeated failures | Five rejects in 120 seconds for one endpoint, IP and account | T1110 |
| DET-003 · Success after failures | 5715 after three rejects within 300 seconds on the same identity tuple | T1078 |
| DET-004 · Privileged editor | Root sudo invokes visudo or sudoedit | T1548.003 |
| DET-005 · Account administration | Root sudo invokes user or group management tools | T1098 / T1136.001 |
| DET-006 · File integrity | Add, modify or delete on two sensitive configuration paths | Configuration drift |

### Deployed rules

| [XML source](detections/lab.xml) | Level | Manager logtest | Live endpoint alert |
|---|---:|---|---|
| 110641 · Privileged editor | 8 | Passed with visudo | Unobserved |
| 110642 · Account administration | 9 | Passed with usermod | Unobserved |

The first sudo sample triggered **5403**, Wazuh’s first-use rule. In the same logtest session both synthetic positives matched their intended child rules. Both negative controls stayed at **5402**. No account or policy change was needed.

[Detection catalogue](detections/README.md) · [Engine evidence](detections/README.md#manager-engine-evidence) · [Fixture tests](detections/check.py)

## Threat hunting

Four searches ran on the live Indexer. The windows differ from the Dashboard range. Each link opens the query and investigation procedure.

| Hypothesis | Source and investigation | Hits |
|---|---|---:|
| [001 · Success after failures](documentation/hunts.md#hunt-001--unexpected-authentication-sequence) | Order SSH alerts by identity in an 11-minute window | 1 success |
| [002 · Unexpected privilege](documentation/hunts.md#hunt-002--privileged-commands-outside-maintenance) | Compare sudo commands with approved work over 24 hours | 0 |
| [003 · Unapproved accounts](documentation/hunts.md#hunt-003--unexpected-provisioning) | Correlate syslog creation events and sudo over 7 days | 0 |
| [004 · Sensitive file changes](documentation/hunts.md#hunt-004--sensitive-configuration-drift) | Review 48 hours of FIM by path and event order | 0 |

Zero hits mean the query found no matching indexed documents in that window. Check source coverage, retention and decoder behavior before drawing a security conclusion.

## Incident investigation

**IR-001 · Real authentication record.** The journal recorded a public-key login at 06:55:42 UTC on 4 December. The [indexed alert](automation/ev-lin.json) followed at 06:55:44.909 UTC. The hunt found one success and no failure sequence. The approved verification session explains the login with moderate confidence. The 2.909-second gap includes clock effects.

**IR-002 · Tabletop.** A synthetic sudo record showed a privileged editor invocation. Compare the change ticket and policy diff before escalating. Editor use alone cannot establish a write.

**IR-003 · Tabletop.** A synthetic file sequence showed creation, modification and deletion. Compare baseline hashes and package transactions to distinguish atomic replacement from unexplained deletion. No live file was changed.

[Case reports and response template](documentation/response.md)

## Python security automation

The [standard-library CLI](automation/report.py) validates timestamps and fields, converts times to UTC, classifies alerts by group and counts agents, rules, levels and source addresses. It writes CSV and Markdown locally.

**Historical replay** · One valid record, zero rejected records, level 3, category `authentication_success`. The sanitized input omits the source IP.

[Input](automation/ev-lin.json) → [CSV](automation/ev-lin-report/alerts.csv) · [Markdown report](automation/ev-lin-report/summary.md) · [Synthetic sample](automation/sample.jsonl)

## Testing and validation

**8/8 automated tests passed** across the [detection model](detections/check.py), [reporter unit tests](automation/test_report.py) and [CLI integration test](automation/test_integration.py). The [evidence matrix](documentation/validation.md) separates live observations, controlled inputs and untested scenarios.

## Quick start

From the repository root, use Python 3.11 or newer. No VM, credentials or network access are required for this replay.

```sh
python automation/report.py automation/ev-lin.json automation/generated/replay
python -m unittest discover -s automation -v
python detections/check.py
```

Expect `REPORT_DONE valid=1 invalid=0`. Choose a new output directory on repeat runs. See the [CLI reference](automation/README.md) for input formats and error handling.

For the full lab, follow [requirements](PROJECT_SPEC.md) → [host preparation](documentation/operations/host-preparation.md) → [SOC server](documentation/setup/soc-srv-provisioning.md) → [Wazuh](documentation/setup/wazuh-deployment.md) → [endpoint enrollment](documentation/endpoints.md).

## Repository structure

| Path | Contents |
|---|---|
| [architecture](architecture/) | Topology, sizing and design decisions |
| [detections](detections/) | Wazuh XML, detection logic and controls |
| [documentation](documentation/) | Runbooks, hunts, investigations and evidence |
| [automation](automation/) | Reporter, reviewed input, outputs and tests |
| [assets](assets/) | Editable portfolio artwork and social preview |

## Limitations and roadmap

- **Linux v1.0.0** is [published](https://github.com/datcaq/soc-homelab/releases/tag/v1.0.0). Live custom-rule alerts, long-term retention and the independent API TLS name check remain open.
- **Windows v1.1** includes licensing, baseline validation, Agent enrollment, Sysmon and Windows hunting. Windows monitoring has not been accepted.
- **Security gate** · No attack simulation has been performed. [Hypervisor remediation](documentation/setup/vmware-upgrade.md) and separate approval are required first.

[Roadmap](ROADMAP.md) · [Open work](TODO.md) · [Validation](documentation/validation.md)

## Author

[**datcaq**](https://github.com/datcaq) · Security Operations · Detection Engineering · Blue Team · Security Automation

[Three-minute technical walkthrough](documentation/portfolio.md)
