# WIN-ENDPOINT post-installation

The owner completed clean installation and offline OOBE. The installed build and license state await guest evidence. The verified installation image identifies as EnterpriseEval, amd64, en-US, build 26300.9457.

## Offline checks

Open an elevated PowerShell in the WIN-ENDPOINT console. Run the following read-only checks. Keep raw licensing output and device identifiers private.

```powershell
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion' |
    Select-Object EditionID, DisplayVersion, CurrentBuild, UBR, BuildLabEx
Get-CimInstance Win32_OperatingSystem | Select-Object Caption, OSArchitecture, FreePhysicalMemory
Get-CimInstance Win32_ComputerSystem | Select-Object Name, NumberOfProcessors, NumberOfLogicalProcessors, TotalPhysicalMemory
Get-Disk | Select-Object Number, PartitionStyle, Size, IsBoot, IsSystem
Get-Partition | Select-Object DiskNumber, PartitionNumber, DriveLetter, Type, Size
Get-Volume -DriveLetter C | Select-Object Size, SizeRemaining
Confirm-SecureBootUEFI
Get-Tpm | Select-Object TpmPresent, TpmReady
Get-CimInstance -Namespace root/cimv2/security/microsofttpm Win32_Tpm | Select-Object SpecVersion
Get-PnpDevice -PresentOnly | Where-Object Status -ne 'OK' | Select-Object Class, FriendlyName, Status
Get-Service VMTools, EventLog, W32Time, WinRM, SharedAccess
Get-LocalUser | Select-Object Name, Enabled
Get-LocalGroupMember -SID 'S-1-5-32-544' | Select-Object Name, ObjectClass
Get-MpComputerStatus | Select-Object AntivirusEnabled, RealTimeProtectionEnabled, AntivirusSignatureVersion, AntivirusSignatureLastUpdated
Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction
Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System' | Select-Object EnableLUA
Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Terminal Server' | Select-Object fDenyTSConnections
Get-SmbShare | Select-Object Name, Special
Get-BitLockerVolume -MountPoint C: | Select-Object VolumeStatus, ProtectionStatus
Get-NetIPConfiguration
Get-NetRoute -DestinationPrefix '0.0.0.0/0','::/0' | Select-Object InterfaceAlias, DestinationPrefix, NextHop
Get-NetIPInterface | Select-Object InterfaceAlias, AddressFamily, Forwarding
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 10 HotFixID, InstalledOn
[pscustomobject]@{
    ServicingReboot = Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending'
    UpdateReboot = Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'
    PendingFileOperations = [bool]((Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager').PSObject.Properties['PendingFileRenameOperations'] -and (Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager').PendingFileRenameOperations)
}
cscript.exe //Nologo "$env:windir\system32\slmgr.vbs" /xpr
cscript.exe //Nologo "$env:windir\system32\slmgr.vbs" /dlv
Get-TimeZone | Select-Object Id
[DateTimeOffset]::UtcNow.ToString('o')
w32tm /query /status
```

Share the license status, reason/error, and expiry if reported. Omit product keys, product IDs, activation IDs and installation IDs. Compare CurrentBuild and UBR with the ISO metadata. If the numeric build differs, inspect the guest's Panther setup logs locally to trace the installed image. The watermark alone does not settle the image provenance or distinguish failed activation from a completed evaluation period.

If VMware Tools is absent, use the signed installer on the bundled Tools DVD. Choose Typical and restart if requested. Verify the service, driver status, and an ongoing host-side heartbeat after reboot. Eject the Tools ISO after verification and leave the CD/DVD startup connection disabled.

## Acceptance

- Verify the guest boots from the installed disk. Apply the approved WIN-ENDPOINT hostname and UTC time zone inside the guest. Verify after any required reboot.
- Test host and SOC-SRV reachability within active firewall policy. Document blocked ICMP separately. Verify default routes, forwarding and Internet Connection Sharing inside the guest.
- Compare three guest UTC readings against the midpoint of host UTC sampled immediately before and after each query via an authorized managed channel. Use half the elapsed time as the uncertainty bound. Pass when the absolute offset plus uncertainty is within two seconds for each sample. Review host time health and guest W32Time before choosing VMware Tools sync.
- If Microsoft online activation or updates are required, obtain owner approval for a temporary WIN-ENDPOINT-only VMnet8 NIC. Keep VMnet1, consolidate activation, Windows Update, Defender signatures and required drivers into one maintenance window, then disconnect the temporary NIC, disable its startup connection and recheck isolation.
- Record actual activation and expiry privately. If the evaluation ends, redeploy WIN-ENDPOINT with appropriately licensed media and repeat acceptance.
- Create WIN-ENDPOINT-CLEAN-BASELINE after the license, VMware Tools, security and firmware, guest isolation, gross clock sanity, update and reboot checks pass. Verify snapshot listing and cold boot. Restore remains a separate test.

### Guest execution checkpoint

Resolve the optical volume by label SOC_WIN_MAINT. Run MAINT.PS1 -Stage Preflight in an elevated guest process with RemoteSigned limited to that process. Require SECURITY_PREFLIGHT_OK and inspect the reported routes and address separately. A successful host input count or connected optical drive cannot prove guest execution. Keep the second NIC disconnected if the console is unavailable. Follow [Windows collection](windows-collection.md) after servicing.

The optional PendingFileRenameOperations value is one reboot indicator. Its absence does not rule out a pending reboot. The owner authorized temporary VMnet8 maintenance for WIN-ENDPOINT only. Verify guest UTC, effective inbound Block on all firewall profiles, Defender protection, disabled forwarding and stopped ICS before connecting the NIC. The previous maintenance ISO provided Preflight, Activate and Verify stages. Its SHA-256 is 94C623060D9CED04897E01DB6B8E916989913ACFE87CEFEA032CC5B068E034DE. Use the [current maintenance and collection procedure](windows-collection.md). Record failed activation separately and continue safe independent servicing. Require Licensed status and positive remaining time for baseline acceptance. After maintenance or a blocking failure, disconnect VMnet8 and confirm no IPv4 or IPv6 default route.
