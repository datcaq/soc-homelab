# Changelog

## Unreleased · Portfolio presentation

- Added editable diagrams, a social preview and a guided walkthrough of the Linux evidence. The published v1.0.0 release and its original measurements are unchanged.

## v1.0.0 · Linux milestone

- Added the SOC Monitoring saved objects and a sanitized capture of Linux alerts. Verified four matches for rule 5715 in the saved range.

- Scoped the release to Linux delivery, tested sudo rules, four hunts and reproducible alert review. Windows monitoring remains scheduled for v1.1.

- Verified Linux agent reconnection, four Indexer searches and two custom sudo rules on the Manager. Added engine results and sanitized login evidence.

- Added a sanitized historical SSH alert, reproducible CLI output and an integration regression test. Rechecked Broadcom VMSA-2026-0011.

## 2026-12-14 · Local portfolio revision

- Linked the verified Linux login to the investigation record. Separated Windows licensing from shutdown attribution.
- Added six detection models, two candidate rules, five hunts, three case reports, an offline reporter, fixture tests and a demo. No production deployment or remote release.

## Earlier integration notes

- Recorded the Windows license warning and local enrollment helper tests. No live manager or firewall change was made during these tests.

- Recorded the distinction between host input delivery and guest execution. Added preflight, enrollment cleanup and Sysmon evidence checks to the Windows runbooks.

- Connected the Windows maintenance ISO via the native Workstation tab menu and confirmed VMnet8 remained disconnected. Guest execution is pending.

- Recorded the isolated Windows boot, maintenance media checks and Windows collection procedure. The second adapter is configured for VMnet8 with startup connection disabled.

### Documentation

- Documented the approved guest allocations, rollout order, VMnet1 addressing plan and 250 GiB storage budget.
- Added the host capacity and VMware network observations, version register and three architecture decision records.
- Specified six detection use cases, three investigation deliverables, offline reporting, test metrics and the phase review process.

- Prepared guides for host capacity, VMware upgrade, trusted installation media and the first Ubuntu guest. Recorded the accepted design targets.

### Repository maintenance

- Extended the Python ignore template to cover private lab material and generated reports. Added scoped exceptions for reviewed log fixtures.

### SOC-SRV baseline

- Verified installed Ubuntu boot, host-only networking, restrictive UFW and Ed25519-only SSH.
- Created and listed the powered-off clean Ubuntu snapshot. Cold boot and post-snapshot validation remain pending.

- Accepted the SOC-SRV baseline after cold boot and key-only SSH checks. Created and booted LIN-ENDPOINT from verified Ubuntu media.

### Linux endpoint baseline

- Validated host-only isolation, SSH hardening, the UFW allowlist and offline VMware Tools time sync after cold boot.
- Created and verified LIN-ENDPOINT-02-Time-Synchronized-Baseline alongside snapshot 01.

### Windows endpoint provisioning

- Verified the Microsoft Enterprise Evaluation image and provisioned the powered-off WIN-ENDPOINT with UEFI, Secure Boot and a single VMnet1 NIC. Verified VM encryption and vTPM 2.0 initialization. The first UEFI optical boot timed out before Windows Setup could be verified.

- Recorded WIN-ENDPOINT offline OOBE completion, UEFI Windows Boot Manager selection and replacement of the detached Windows installation ISO with official VMware Tools media. Added the post-install validation procedure.

- Recorded the verified Windows guest build and Evaluation activation blocker. Corrected optional pending-reboot registry handling and validated an offline maintenance ISO.

- Recorded Phase 03 authorization, pinned Wazuh installer integrity evidence and the SOC-SRV SSH preflight blocker.

- Accepted Linux Agent enrollment and indexed SSH authentication telemetry. Staged the verified Windows Agent MSI and signed Sysmon package outside Git.
