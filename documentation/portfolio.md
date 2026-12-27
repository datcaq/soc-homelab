# SOC Home Lab | Linux Security Monitoring & Detection Engineering

[Published release](https://github.com/datcaq/soc-homelab/releases/tag/v1.0.0) · [Dashboard](soc-monitoring.jpg) · [Evidence](validation.md)

## CV project entry

**Stack** · Wazuh 4.14.11, Filebeat, Ubuntu Server, VMware Workstation, OpenSSH, UFW, Python

- Deployed a Wazuh SIEM for Linux monitoring, restricted agent traffic with UFW and secured Dashboard access through a loopback SSH tunnel.
- Designed six detection cases, deployed two custom sudo rules after positive and negative logtests and ran four threat hunts against indexed alerts.
- Investigated an SSH login from journal to alert and built a Python CLI to normalize timestamps and export CSV and Markdown reports.

## LinkedIn project description

I built a Linux security monitoring lab to answer a question I expect to face during alert triage. How much can a successful login actually tell me?

I followed a public-key login from the Linux journal to Wazuh rule 5715. The verification session explained the activity. The wider Dashboard window contained 307 indexed alerts, so I used narrower hunt windows to test specific hypotheses.

The most useful debugging lesson came from Wazuh’s first-use behavior. My first sudo sample triggered rule 5403. Keeping the controls in the same logtest session let me verify two custom rules without changing an account. I also built a Python reporter so others can replay the sanitized evidence offline.

Project and reproducible demo: https://github.com/datcaq/soc-homelab

## Technical interview notes

| Question | Evidence to discuss |
|---|---|
| How do you prove delivery? | Compare the journal, agent identity and indexed event. Agent Active alone only establishes connectivity. |
| Why close enrollment? | Registration used temporary, source-restricted TCP 1515 access. The Linux agent continued sending events over TCP 1514. |
| Why did the first rule test differ? | First-use 5403 can take precedence. Subsequent controls exercised parent 5402 in the same session. Both children passed controlled tests. Live matches remain unobserved. |
| Why did the sudo hunt return zero while the dashboard shows two? | The queries used different time windows. Compare exact filters, source coverage and retention before interpreting silence. |
| Can you measure latency from the first login? | The timestamps differ by 2.909 seconds. Clock alignment and source precision prevent a reliable latency estimate. |
| How do you protect evidence? | Pin SSH host keys, avoid agent forwarding, retain raw data privately and export only reviewed fields. |

## 60-second introduction

I built an isolated lab to practice the work behind a SOC alert. I deployed Wazuh on Ubuntu, connected a Linux endpoint and followed a real SSH login from the source journal to the Indexer. The login was part of an approved check, so I documented why the evidence supported a benign verdict. I then designed six detection cases and deployed two rules for privileged editing and account administration. I tested them in the Manager with synthetic inputs and kept that evidence separate from live alerts. Four hunts helped me practice scoping by identity and time. Finally, I wrote a Python tool that lets a reviewer reproduce the report from one sanitized event without logging into my lab.

## Three-minute technical walkthrough

| Time | Show | Explain |
|---|---|---|
| 0:00–0:30 | [Architecture](../assets/architecture.svg) | Trace VMnet1, enrollment closure, agent transport and the analyst tunnel. Identify the planned Windows branch. |
| 0:30–1:00 | [Dashboard](soc-monitoring.jpg) | Point to 307 alerts, four 5715 matches and two 5402 matches. Separate endpoint volume from heartbeat status. |
| 1:00–1:30 | [HUNT-001](hunts.md) and [IR-001](response.md) | Narrow the range to 11 minutes. Reconcile one successful login with the approved session. Explain the limit of the verdict. |
| 1:30–2:10 | [Rule XML](../detections/lab.xml) and [logtest](../detections/README.md#manager-engine-evidence) | Compare 5403, 5402 and the custom child rules. Show a negative control. |
| 2:10–2:45 | [Offline replay](../README.md#quick-start) | Run the CLI. Compare the UTC row, rule and severity with the checked-in report. Explain malformed input handling. |
| 2:45–3:00 | [Validation matrix](validation.md) | Close with the unobserved custom alerts, Windows roadmap and hypervisor security gate. |

Use the reviewed screenshots and exports during a public demo. Keep credentials and private records off screen.
