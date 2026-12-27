# Project tasks

Retain the deployed rules. Observe real custom alerts only during approved maintenance. Review first-use sudo coverage.

## Current priorities

- Review retention and source coverage for the empty hunt windows.
- Resolve the [Windows gate](documentation/endpoints.md). Leave NAT and enrollment closed until needed. Validate both event channels before accepting Windows.
- Resolve API TLS identity, review hypervisor patches, confirm clock stability, independently reproduce the demo and review all changes before any publication.

Next input — inspect the existing guest MAINT.PS1 output without rerunning completed stages. Separate the license watermark from the official activation response. Reconfirm the current endpoint address immediately before applying any scoped rule.

Check the Windows System log near 2026-12-13 07:38:04 UTC for shutdown initiator and reason after sign-in. Do not attribute the shutdown to licensing without guest evidence.

Windows priority — obtain the guest preflight result from an elevated session. Keep VMnet8 disconnected until Windows confirms the maintenance volume, current VMnet1 lease and enabled protections. Verify each servicing result independently if activation interrupts the wrapper.

P0 is an upcoming decision or prerequisite. P1 is required for the MVP. Completed records a finished deliverable or owner decision. Verified records an observation or check. Planned and Not Tested identify future actions and outstanding test evidence.

| Task | Priority | Dependency | Status | Acceptance criterion |
| --- | --- | --- | --- | --- |
| INIT-01 Verify remote and clone | P0 | Owner URL | Verified | main tracks origin/main and three original files exist |
| DES-01 Review Phase 01 design | P0 | INIT-01 | Completed | Owner approved the architecture, rollout, seven-day alert retention and 60-second latency target |
| SEC-01 Apply and validate repository exclusions | P0 | INIT-01 | Verified | 32 excluded and 17 allowed sample paths passed. All three tracked files were checked |
| PREP-02A Review preparation guides | P0 | DES-01, SEC-01 | Completed | Owner accepted the four preparation guides and authorized the Phase 02B preflight |
| VM-01 Upgrade and verify Workstation | P0 | DES-01 | Deferred | Retain 17.6.2. Revisit patching in a maintenance window after cold backup and restore planning |
| VM-02U Verify Ubuntu Server media | P0 | DES-01 | Verified | On 28 November the local 24.04.5 amd64 server ISO matched the entry in the Canonical-signed checksum manifest |
| VM-02W Select Windows guest media | P1 | DES-01 | Deferred to Windows endpoint phase | Confirm entitlement or evaluation terms and verify the selected file after its download is authorized |
| NET-00 Back up VMware network settings | P0 | DES-01 | Verified | Private copies of four configuration files, two VMnet registry exports and a host snapshot of network settings matched all seven entries in the backup manifest |
| GIT-02B Review four local commits before push | P0 | Owner authorization for commits | Completed | Four reviewed commits published by fast-forward. Follow-up documentation remains local |
| NET-01 Recheck address ownership, routes and sharing | P0 | DES-01 | Planned | Reconcile static guests, DHCP and any active VPN before IP assignment |
| VM-03 Create guest baselines in approved order | P0 | Verified media for the selected guest, NET-01, owner confirmation for VM creation | SOC-SRV and LIN-ENDPOINT accepted; WIN-ENDPOINT media verified and VM configured; encryption, vTPM and pre-boot resource check verified; Windows installation and offline OOBE complete; guest build and Tools verified; validate effective firewall and UTC, activate Evaluation, update, restore isolation and complete snapshot acceptance | Current headroom adequate, guests boot, clocks align and rollback is verified |
| NET-02 Validate network modes | P0 | VM-03 | Planned | Demonstrate intended reachability and denied egress in simulation mode. Test service ports once their services exist |
| SIEM-01 Deploy SIEM | P1 | SOC-SRV baseline | Functionally accepted: services, HTTPS and Dashboard API passed; API certificate name mismatch remains open | Verify T-01 delivery with the first agent in Phase 04 |
| LOG-01 Connect Linux and Windows | P1 | SIEM-01 platform ready | Planned | T-02 agent activity and four telemetry sources validated |
| DET-01 Validate six use cases and two rules | P1 | LOG-01 | Planned | T-03/T-04 meet per-case controls and live criteria |
| IR-01 Investigate three cases | P1 | DET-01 | Planned | T-05 links each UTC timeline and verdict to evidence |
| PY-01 Test offline reporter | P1 | IR-01 and reviewed input | Planned | T-06 produces two groups, 3 valid, 1 invalid and safe outputs |
| QA-01 Measure and reproduce | P1 | DET-01, IR-01, PY-01 | Planned | Complete T-01–T-07, including resource use, retention, repeat and sample counts |
| PUB-01 Review release | P1 | QA-01, SEC-01 and owner authorization | Linux v1.0 published | Reviewed staged files and README claims, evidence links and authorized publication |

## Private evidence and generated files

Keep raw exports in an excluded private directory. Place reviewed text logs in `sample-logs/sanitized/` and regenerated outputs in `reports/generated/` or `automation/generated/`. See the [active ignore rules](.gitignore). Review staged contents separately before any authorized commit.

Phase 03 priority: verify live SOC-SRV capacity, package state and host-only SSH. Obtain approval for a single temporary SOC-SRV VMnet8 maintenance window if needed, install Wazuh 4.14.11 all-in-one, verify Manager, Indexer, Dashboard and Filebeat, and test HTTPS from the host over VMnet1. Run only one temporary NAT session at a time. WIN-ENDPOINT activation, updates, hostname, isolation and snapshot remain open. Defer precise UTC acceptance to Phase 08 or earlier timestamp-dependent tests.

Phase 03 NAT approval received. Pending execution gates: free host RAM for SOC-SRV restart, review the refreshed kernel upgrade transaction, and then install and validate the central services.

Phase 03 closeout: Dashboard-to-API GET /manager/status returned HTTP 200. Track the independent API TLS name mismatch as an open hardening item. Phase 04: boot LIN-ENDPOINT when host headroom allows, transfer the verified amd64 package over VMnet1, and limit SOC-SRV TCP 1514 and temporary TCP 1515 to the verified endpoint address. Remove the enrollment rule after enrollment. Verify Active state and correlate a normal successful SSH login with actual endpoint telemetry and an indexed alert if emitted.

Linux Agent Active and indexed SSH authentication telemetry are accepted. Optical media is connected. Verify the SOC_WIN_MAINT filesystem inside Windows and run MAINT.PS1 -Stage Preflight before enabling temporary NAT. Obtain a secure guest execution channel without credential arguments. Complete servicing and offline checks, then verify WIN-ENDPOINT-CLEAN-BASELINE before installing either package. Follow the [Windows collection runbook](documentation/setup/windows-collection.md) and retain sanitized source and index evidence.
