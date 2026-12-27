# Lab inventory

Figures are a dated capacity sample for the design review. The owner keeps the original handbook, VM files, ISO media and private evidence outside the Git working tree.

| Host item | Observation | Source |
| --- | --- | --- |
| Platform | Lenovo ThinkPad T14 Gen 5, x64, Windows 11 Pro | Phase 00 host survey |
| Processor | AMD Ryzen 7 PRO 8840U, 8 physical cores, 16 logical processors | Phase 00 CPU inventory |
| Memory | 32 GiB installed, 30.65 GiB visible, 9.30 GiB available at 22:26 UTC+07 | DIMM inventory and Windows OS memory counters |
| System volume | 556.58 GiB free of 798.34 GiB | Phase 02A at 16:19, previous volume size |
| Lab volume | 682.75 GiB free of 986.61 GiB | Phase 02A at 22:26, previous volume size |
| Firmware virtualization and VBS | Firmware virtualization enabled at initial survey. VBS running and WHP installed in Phase 02A | Host survey |
| Networking | Dedicated VMware host adapter with a separate VMware NAT network | Phase 01 adapter and VMware configuration inspection |
| Guest assets | Three approved guest roles | [Resource allocation](../architecture/resource-allocation.md) |

Measurements are dated 27 November 2026 (UTC+07). Windows reported 11.01 GiB available at 16:19 and 9.30 GiB at 22:26. Recheck volatile counters before boot. Grouped working sets were inspected to explain current memory pressure. Application names, personal paths, network identifiers outside the lab and process details are excluded from this public inventory.

VMnet1 host and proposed guest addresses are listed where needed in the [network design](../architecture/network-design.md). Runtime agent IDs, endpoint connection dates, guest builds and measured VM resource use should be added after deployment and verification.

SOC-SRV baseline snapshot: SOC-SRV-01-Clean-Ubuntu-Baseline, created with the guest off and verified in VMware. Runtime observed before snapshot: one VMnet1 NIC, 48 GiB free on root and key-only SSH. Post-snapshot boot awaits sufficient host memory.

LIN-ENDPOINT: 2 vCPUs, 2048 MB, 24 GiB growable disk, UEFI and VMnet1 host-only. Installation media boot verified; installed OS and DHCP remain pending.

LIN-ENDPOINT booted from the installed disk with the ISO disconnected. VMware Tools reported 192.168.175.135 on VMnet1. Guest filesystem, route and clock verification are pending.

LIN-ENDPOINT accepted on kernel 6.8.0-151-generic and VMnet1 DHCP. The VM is powered off. Both baseline snapshots were listed in VMware; restore has not been tested.

WIN-ENDPOINT (powered on at the 3 December 2026 pre-installation check): Windows 11 x64 guest type, one socket with two cores, 6144 MB RAM, 80 GiB sparse SATA disk, verified ISO on SATA CD/DVD, UEFI and Secure Boot configured. One custom VMnet1 host-only adapter is present. Shared folders, clipboard, drag and drop, and nested virtualization are disabled in the VM configuration. VM encryption is enabled, and the VMware power-on log confirms vTPM 2.0 initialized. Runtime guest networking remains untested.

WIN-ENDPOINT reached the Desktop after offline OOBE. VMware logged UEFI Windows Boot Manager and replacement of the Windows installation media with the bundled Tools ISO. The single VMnet1 NIC remains configured. Guest network, security, Tools service and activation checks are pending.

WIN-ENDPOINT guest evidence confirms one socket, two logical processors, approximately 6 GiB RAM and an 80 GiB GPT boot disk with EFI, MSR, Windows and Recovery partitions. TPM 2.0 and Secure Boot are active. Guest IPv4 is 192.168.175.136 on VMnet1. BitLocker volume encryption is complete but protection is off.
