# Implementation roadmap

## Windows v1.1

Keep VMware remediation in this milestone. Confirm the applicable vendor fix, installer signature, backup and rollback before any separately authorized upgrade. Simulation remains gated.

Linux monitoring and detection engineering form v1.0. Keep the encrypted Windows VM intact. No replacement or purchase is authorized.

1. Review the installed EnterpriseEval licensing record, remaining grace, expiration output and System shutdown events. Notification status 5 and 0xC004F009 establish expired grace. They do not establish the full evaluation end date. Use official activation only if eligible, with temporary NAT during maintenance. Disconnect it on failure.
2. If activation is unavailable, request approval for a separate Windows 11 Pro VM with valid virtualization rights and official Microsoft media. Retain UEFI, Secure Boot, vTPM and host-only VMnet1.
3. Complete updates and the [offline security baseline](documentation/endpoints.md). Verify isolation, no pending reboot and a clean pre-agent snapshot.
4. Follow the [Windows collection procedure](documentation/setup/windows-collection.md). Verify Agent Active, remove temporary enrollment access and collect Security, System, Application and Sysmon Operational logs.
5. Check field mappings before enabling Windows detections and HUNT-005. Trace a normal logon and benign process creation from local event ID and UTC to the indexed document. Preserve negative controls and redacted evidence. Review Windows acceptance separately from the simulation security gate.

Phase 08 now includes historical CLI replay. Phase 09 now includes Manager engine tests, live Linux hunt results and reconnection evidence. Windows remains open. Phase 10 delivered the published Linux v1.0.0 release.

## Current execution order

Phase 03 is functionally accepted. Phase 04 remains partial. The owner approved independent work through Phase 10. See [validation](documentation/validation.md) for evidence levels. Fixture work does not close the original live UC acceptance gates.

Phase 04 checkpoint — Windows media is attached. The guest preflight result is pending. Local enrollment logic tests are complete. Live enrollment and indexed Windows events remain pending a serviced, isolated guest and verified clean snapshot.

Advance after the owner reviews the preceding phase. The handbook's 21 study days are a pacing suggestion. Use the acceptance records to determine the actual schedule.

| Phase | Goal and work | Dependencies | Deliverables | Definition of done |
| --- | --- | --- | --- | --- |
| 00 Project initialization | Read handbook and survey workspace, hardware, software and Git | Existing workspace and handbook | Feasibility report | Owner reviews findings and selects target roles, platform and budget |
| 01 Repository, architecture and network | Clone upstream, refresh capacity, inspect VMware, design topology and tests | 00 and owner-supplied URL | Management documents, three diagrams, three ADRs, inventory, version register and proposed ignore rules | Verify clone, documentation and requirements coverage. Assign runtime checks and obtain owner review of design and ignore proposal |
| 02 Virtual infrastructure | Check hypervisor compatibility, image provenance, available RAM, addressing, time and isolation | 01 approval, authorization for downloads and changes, Windows entitlement | Three guest baselines and sanitized network observations | Each guest boots, rollback works on a baseline, host-only connectivity and denied egress are demonstrated |
| 03 Wazuh SIEM | Install compatible central components, secure credentials, check TLS, services, restart and dashboard | SOC-SRV baseline accepted and Phase 03 authorized | Deployment notes, version record and private recovery material | T-01 platform health and HTTPS pass. Confirm alert delivery with first agent in 04 |
| 04 Endpoint monitoring | Enroll Linux then Windows, enable selected sources, baseline FIM | Accepted Phase 03 platform and baseline of each endpoint at enrollment | Sanitized settings and source-to-manager evidence | T-02 active agents and fields verified. Close T-01 end-to-end delivery with first indexed alert |
| 05 Detection engineering | Validate six hypotheses, controls, two custom rules and ATT&CK rationale | 04 telemetry | Coverage matrix, rules, positive/negative and live evidence | T-03/T-04 pass with actual rule IDs, limitations and fixture labels |
| 06 Threat hunting | Scope five hypotheses | 05 fields | [Workbook](documentation/hunts.md) | Confirm mappings and retain results |
| 07 Incident investigation and response | Triage, hunt related events, construct UTC timelines, document scope and verdict | 05 alerts | IR-001 through IR-003 | T-05 links each conclusion to evidence, confidence, action and cleanup |
| 08 Python security automation | Build offline summarizer, handle malformed rows and safe spreadsheet output | 07 case context and reviewed fixtures | Python CLI, tests, CSV and Markdown examples | T-06 reproduces expected group counts and invalid-row handling |
| 09 Testing and evaluation | Run T-01–T-07, measure retention, latency, false positives, resources and repeatability | 02–08 artifacts | Test matrix, measurements, failures and limitations | Independent replay of one case, complete evidence and owner disposition of outstanding issues |
| 10 GitHub portfolio and release | Curate README, diagrams, evidence links, demo and release notes | 09 review and owner authorization | Portfolio, demo and optional release | Staged content reviewed for secrets, claims trace to measured results and publication is approved |

The owner accepted the Phase 01 design, including seven days of searchable alerts and an event-to-manager-alert target of at most 60 seconds. Phase 02A prepared the four runbooks and the owner accepted them. Phase 02B starts with the private network backup and Ubuntu media verification. Guest creation and power-on await explicit owner confirmation after compatibility and host checks. Operational results remain Not Tested. Start with [host preparation](documentation/operations/host-preparation.md).

Roll out SOC-SRV, then LIN-ENDPOINT, then WIN-ENDPOINT, then integrate. See [requirements and test IDs](PROJECT_SPEC.md) and [open work](TODO.md).

Phase 02B SOC-SRV acceptance is complete. Phase 02C LIN-ENDPOINT provisioning is in progress.

Phase 02C LIN-ENDPOINT acceptance is complete. WIN-ENDPOINT media is verified and the powered-off VM is configured. Encryption and vTPM are verified. The first UEFI optical boot timed out. The owner subsequently completed Windows Setup and offline OOBE. WIN-ENDPOINT post-install validation and snapshot acceptance remain open.

The Windows endpoint will use Enterprise Evaluation while eligible. After evaluation, redeploy from appropriately licensed Windows media and repeat endpoint acceptance without changing the Linux guests.

The owner authorized Phase 03 while WIN-ENDPOINT maintenance remains open. Bring the SOC-SRV dashboard online first and enroll each endpoint when its baseline is eligible. Validate the formal Windows guest UTC threshold and long-term clock stability in Phase 09 or before timestamp-dependent tests, whichever comes first. Address hypervisor security risk before any attack simulation.

Phase 03 is functionally accepted. Dashboard sign-in and the default API status request passed. The independent API TLS name mismatch remains a hardening item. Phase 04 has indexed Linux SSH telemetry. The verified Windows ISO is connected. Guest preflight and authenticated management gate the temporary servicing window. Servicing and a clean offline snapshot precede Windows enrollment and source-to-index verification.
