# Version register

Capture the exact build, source and date before changing any deployed component. Phase 00 tool versions below were measured on 26 November 2026. Phase 01 verified the clone and reviewed the design against official documentation on 27 November 2026.

| Component | Observed or proposed version | Status and next check |
| --- | --- | --- |
| Windows host | Windows 11 Pro x64 25H2, build 26200.9974 | Observed in Phase 02A |
| VMware Workstation | 17.6.2 build-24409262 | Upgrade deferred. Review the conditional 26H2 target before acquisition. |
| Git for Windows | 2.51.1.windows.1 | Observed in Phase 00, clone verified in Phase 01 |
| PowerShell | 7.6.9 and Windows PowerShell 5.1.26100.9818 | Observed |
| Python / pip | 3.13.9 x64 / 25.3 | Observed. Confirm interpreter when testing the offline CLI |
| OpenSSH client | OpenSSH for Windows 9.5p2 | Observed, optional for management |
| Ubuntu guests | Ubuntu Server 24.04.5 LTS amd64 | Local ISO verified on 28 November 2026 against the authenticated Canonical manifest. Installed on both Linux guests |
| Windows guest | Enterprise Evaluation 26H2 x64 26300.9457 | Installed. Notification mode. Expiry unconfirmed. |
| Wazuh server, indexer, dashboard and agent | 4.14.11-1 | Central stack and Linux agent deployed. Windows agent pending. |
| Filebeat | 7.10.2-2 | Active on SOC-SRV |
| Sysmon | 15.22 | Microsoft signature verified on staged media. Not installed. |

See the [VMware upgrade guide](setup/vmware-upgrade.md) for the security review and the [media guide](setup/iso-preparation.md) for filenames, terms and hashes. Record the actual installed build and local verification result after execution. [Broadcom advisory](https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/25390) · [Broadcom host support matrix](https://knowledge.broadcom.com/external/article/315653/)

Deployment references: [Wazuh quickstart](https://documentation.wazuh.com/current/quickstart.html) · [Microsoft Sysmon](https://learn.microsoft.com/en-us/sysinternals/downloads/sysmon) · [Windows 11 VM requirements](https://learn.microsoft.com/en-us/windows/whats-new/windows-11-requirements).

SOC-SRV baseline runs Ubuntu 24.04.5 LTS, kernel 6.8.0-139-generic and OpenSSH Server 1:9.6p1-3ubuntu13.20. Three generic kernel metapackages await a separate maintenance window. Offline NTP reports unsynchronized; compare UTC before using event timestamps. VMware Workstation remains 17.6.2 with published security fixes available in later builds.

LIN-ENDPOINT uses Ubuntu Server 24.04.5 LTS installation media. The running kernel version awaits guest-side verification.

LIN-ENDPOINT runs Ubuntu 24.04.5 LTS, kernel 6.8.0-151-generic, OpenSSH Server 1:9.6p1-3ubuntu13.20 and VMware Tools 13.0.10.0. VMware Tools periodic time sync is enabled and native guest NTP is disabled. Verify host UTC before time-sensitive tests while W32Time status remains inconsistent.

WIN-ENDPOINT media is Windows 11 Enterprise Evaluation 26H2 x64 EN-US. The verified ISO install image reports EnterpriseEval and build 10.0.26300.9457. Installed build, activation and evaluation expiry will be verified after installation.

The owner observed a Desktop watermark referencing build 26100.ge_release.240331-1435 and an expired license. Use the registry and licensing evidence below to distinguish build identity from the watermark. The ISO install image metadata remains independently verified.

Guest evidence confirms EnterpriseEval 26H2 x64 build 26300.9457, matching the ISO. BuildLabEx is 26100.1.amd64fre.ge_release.240331-1435. VMware Tools 12.4.5 build 23787635 is running. Defender security intelligence 1.437.1.0 is dated 17 September 2025. Evaluation status is Notification; valid expiry is pending.
