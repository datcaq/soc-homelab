# Endpoint operations

### Linux · accepted transport

Use a verified official 4.14.11-1 amd64 agent package on Ubuntu. Confirm the current VMnet1 addresses, agent name LIN-ENDPOINT, agent configuration backup and absence of an existing enrollment before installation. Set WAZUH_MANAGER to the server address and WAZUH_AGENT_NAME to LIN-ENDPOINT during offline package installation. Confirm auth.log exists or select an appropriate journald input, avoiding duplicate collection.

On SOC-SRV check listeners and UFW, then allow inbound TCP 1514 on ens160 from the single endpoint address. Before opening TCP 1515 schedule a transient systemd timer deleting the exact source/interface rule, verify it is armed and arrange immediate cleanup on every exit. Enroll only once. Enable and start wazuh-agent. Verify agent_control -lc, remove temporary enrollment access and read UFW back. Check a normal SSH login against EV-LIN. Retain the timer until closure is confirmed. Reevaluate rules on lease changes.

### Windows · blocked

Desktop warning and earlier EnterpriseEval status 5, reason 0xC004F009 and zero grace indicate notification. Confirm evaluation expiry separately with the current license record and /xpr. A watermark cannot identify a shutdown initiator. Preserve System 1074, 6008 and 41 around the reported shutdown. If truly expired, obtain legitimate replacement media and license with owner approval. No in-place bypass.

For a new diagnostic only when existing output is unavailable, use the attached verified SOC_WIN_MAINT volume in an elevated guest PowerShell. The following reads state without activation.

    $v=@(Get-Volume -FileSystemLabel SOC_WIN_MAINT); if($v.Count -ne 1){throw 'Media'}; & "$($v[0].DriveLetter):\MAINT.PS1" -Stage Verify; Get-WinEvent -FilterHashtable @{LogName='System';Id=1074,6008,41} -MaxEvents 6 | Select-Object TimeCreated,Id,ProviderName

WIN.PS1 -Stage Maintain invokes MAINT.PS1 -Stage Activate when needed, updates Defender and opens Windows Update. Only use during a controlled maintenance window with verified lease, explicit temporary NAT disconnect path and no persistent connection. Limit updates to three rounds. Disconnect NAT on any blocker. Require current Defender, firewall, UAC, TPM, Secure Boot, reviewed BitLocker state, hostname, route isolation and no reboot pending alongside WIN.PS1 -Stage Baseline. Take WIN-ENDPOINT-CLEAN-BASELINE before installing telemetry.

Remote administration requires a dedicated verified public key, host fingerprint verified at console, offline OpenSSH capability and a firewall scoped to VMnet1 host only before service start. No management listener was enabled. Follow [Windows collection](setup/windows-collection.md) after the gate. Require local Security logon and Sysmon process creation records, agent health, and indexed agent.name WIN-ENDPOINT with matching event times.
