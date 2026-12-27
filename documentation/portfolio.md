# Portfolio notes

### CV summary

Built an isolated Wazuh home lab to investigate Linux authentication, validate detection rules and reproduce alert analysis from a sanitized export.

- Deployed Wazuh 4.14.11 on Ubuntu and verified Dashboard API connectivity and indexed Linux SSH telemetry.
- Ran four Indexer hunts, correlated a public-key login with rule 5715 and documented the limits of zero-hit results.
- Designed six Linux detection cases and deployed two Wazuh rules after positive and negative tests with wazuh-logtest.
- Automated offline CSV and Markdown reporting in Python and managed lab access with pinned SSH host keys, an authentication agent and a loopback-only Dashboard tunnel.

### LinkedIn draft

My SOC home lab started with a simple question. Can I explain a login from its original record to the analyst's verdict? I matched an SSH public-key login to Wazuh rule 5715, documented the limits of timestamp comparisons and built repeatable checks for detection logic. I ran four Linux hunts and deployed two sudo rules after testing them with synthetic inputs on the Manager. A Python CLI lets a reviewer reproduce the report without accessing my lab. Windows monitoring is the next milestone.

### Interview and demo

1. Draw the VMnet1 path in the README. Explain why enrollment and steady-state traffic use different firewall lifetimes.
2. Open SOC Monitoring. Distinguish the 307 indexed alerts from agent heartbeat status. Open EV-LIN and IR-001. A valid key establishes authentication, while authorization requires context. Explain why alert timestamps cannot determine end-to-end latency.
3. Show HUNT-001 and the source fields missing from the shared extract. Use the historical record if index retention has elapsed.
4. Run the two test commands in the README. Contrast the Python regex checks with decoder selection in wazuh-logtest. Show the historical CSV and invalid-row test. The first sudo observation matched 5403, so subsequent controls were tested in the same logtest session.
5. Discuss the Windows licensing gate and what evidence would establish process visibility. Never display credentials, raw events or a private desktop during the demo.
