# SOC Home Lab — Linux Security Monitoring & Detection Engineering

**v1.0 · Linux milestone** · [Evidence](documentation/validation.md) · [Detection rules](detections/lab.xml) · [Demo](documentation/portfolio.md)

A Windows laptop hosts an isolated Wazuh lab. The objective is to trace an endpoint event through collection, detection and investigation, then reproduce the analysis without exposing a live system.

**Verified outcome** · A Linux public-key login was indexed as rule 5715. [Inspect the sanitized evidence and test matrix](documentation/validation.md). After a subsequent boot the Indexer recorded another 5715 login. Two custom sudo rules passed wazuh-logtest and were deployed. The Manager reported LIN-ENDPOINT Active after restart. Windows collection and live endpoint triggers for the two custom rules remain open.

## Architecture and controls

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

Addresses are historical DHCP observations. Check leases before using IP restrictions. VMware Workstation 17.6.2 runs Ubuntu Server 24.04 LTS and Windows Enterprise Evaluation. Wazuh 4.14.11 runs all-in-one with Filebeat 7.10.2. [Design](architecture/system-architecture.md) · [Inventory](documentation/inventory.md) · [Network](architecture/network-design.md).

VMnet1 carries telemetry. NAT is reserved for authorized maintenance. SSH uses pinned host keys and public keys. UFW limits ingestion by source. Enrollment access is temporary. Dashboard access uses a verified CA and loopback tunnel. Retain private keys, backups and raw evidence outside Git.

## Reproduce and investigate

1. Review [requirements](PROJECT_SPEC.md) and [host preparation](documentation/operations/host-preparation.md). Use patched virtualization and dedicated guests. Follow [SOC server provisioning](documentation/setup/soc-srv-provisioning.md) and [Wazuh setup](documentation/setup/wazuh-deployment.md).
2. Follow [endpoint controls](documentation/endpoints.md). Verify Active and correlate an approved SSH session with an indexed event. Windows collection is gated.
3. Open [six detections](detections/README.md), [five hunts](documentation/hunts.md) and [three case records](documentation/response.md). Compare the true login with the synthetic controls.
4. Run offline with Python 3.11+ from this checkout. See [CLI reference](automation/README.md).

```sh
python detections/check.py
python -m unittest discover -s automation -v
python automation/report.py automation/sample.jsonl automation/generated/demo
```

## Repository and evidence

| Directory | Reviewer entry point |
|---|---|
| architecture | Topology, sizing and decision records |
| documentation | Runbooks, evidence, test scope and [demo walkthrough](documentation/portfolio.md) |
| detections | Deployed XML and fixture controls |
| automation | Offline reporter, synthetic input, tests and sample output |

## Screenshots and verifiable evidence

![SOC Monitoring in Wazuh showing Linux alert volume, level distribution, authentication, top descriptions, sudo and FIM](documentation/soc-monitoring.jpg)

**SOC Monitoring** recorded 307 indexed alerts for LIN-ENDPOINT in the saved window. Four matched SSH rule 5715 and two matched standard sudo rule 5402. Neither custom rule was observed in this panel. No alerts matched the two monitored FIM paths. Agent 001 was separately confirmed Active in the agent list.

[Download the saved objects](documentation/soc-monitoring.ndjson) · [Read the validation notes](documentation/validation.md#soc-monitoring)

In Dashboards Management → Saved objects → Import, select the NDJSON bundle and create new objects with unique IDs. Use the existing `wazuh-alerts-*` index pattern or resolve it to the corresponding local pattern. Open SOC Monitoring and adjust the saved UTC interval to your own telemetry. The four saved Lucene queries use the agent name LIN-ENDPOINT and the time picker in Discover. No alert documents are bundled with these objects.

| Review question | Evidence | Result |
|---|---|---|
| Did the Manager reconnect to Linux? | [Service and agent readback](documentation/validation.md#closure-checks) | Agent 001 Active after restart |
| What did a normal login produce? | [Indexed record](automation/ev-lin.json) · [Analyst verdict](documentation/response.md) | Rule 5715, level 3 |
| Did the custom rules match? | [Manager engine results](detections/README.md#manager-engine-evidence) | 110641 and 110642 matched synthetic inputs. Both controls stayed at 5402 |
| What did the hunts find? | [Filters, time windows and counts](documentation/hunts.md) | Four Linux queries returned 1, 0, 0 and 0 hits in their respective windows |
| Can a reviewer reproduce the report? | [CSV](automation/ev-lin-report/alerts.csv) · [Summary](automation/ev-lin-report/summary.md) | One sanitized event, one level 3 result, no rejected records |

Eight automated tests passed. The historical export is a selected record and cannot describe the overall alert distribution.

## Release boundaries

Windows monitoring remains [v1.1 work](ROADMAP.md#windows-v11). No Windows Agent, Sysmon telemetry or attack simulation is claimed. The hypervisor upgrade and independent API TLS identity check remain open.

## Lessons and next steps

A running agent alone cannot establish indexing. A matching certificate fingerprint alone cannot establish hostname validity. Test both paths explicitly. Resolve the Windows license and administration gate, check live custom alert delivery during authorized maintenance and measure retention. Review [open work](TODO.md) and [release gates](documentation/validation.md) before publication.
