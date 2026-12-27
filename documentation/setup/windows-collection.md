# Windows Agent and Sysmon

## Maintenance gate

Use WIN-ENDPOINT-MAINT-TELEMETRY.iso (SHA-256 6679B1D0C62857FF6796277834E843574853A9158818C3E04BAF59E6DAA0D18C). Verify SOC_WIN_MAINT in the guest and locate WIN.PS1, MAINT.PS1, AGENT.MSI and SYSMON64.EXE. Check time, host-only address and protections before temporarily connecting VMnet8. Leave startup connection off. Run WIN.PS1 with process-scoped RemoteSigned and -Stage Maintain. Record any activation error separately because this stage stops before Defender and rename if activation fails. Review up to three Windows Update cycles. Disconnect VMnet8 on completion or interruption.

Run -Stage Baseline offline. Supplement the marker with edition, build, TPM version, BitLocker protection status, pending servicing operations and both routing tables. Never export recovery keys. After a clean shutdown, create and list WIN-ENDPOINT-CLEAN-BASELINE before installing software.

## Enrollment and evidence

Use the five-minute transient systemd timer from the accepted Linux enrollment procedure with a unique Windows unit name. Before opening TCP 1515 verify that the timer is active and its deletion command matches the exact Windows source, ens160, protocol and port. Abort on an unexpected existing rule or duplicate identity. Check the full manager roster for duplicates, including disconnected agents. Always reread UFW after cleanup, including on timeout.

1. Run -Stage Telemetry to validate media only. Verify the MSI signature from Wazuh and the Microsoft signature on Sysmon 15.22. Confirm the actual VMnet1 lease, manager address and absence of duplicate registrations.
2. On SOC-SRV scope UFW to ens160 and the verified single source. Preserve Linux TCP 1514. Arm and verify a manager-side timed deletion of the exact Windows TCP 1515 rule before adding it. Remove it immediately on success or failure and verify closure. Keep only the endpoint-specific TCP 1514 allowance for transport.
3. Install Agent 4.14.11-1 using the verified manager address and WIN-ENDPOINT name. Confirm the assigned ID and Active state. Install Sysmon with defaults if no reviewed policy exists. Check the service and Operational channel. Do not assume network events are enabled.
4. Back up ossec.conf. Preserve existing queries and add only missing eventchannel inputs for Security, System, Application and Microsoft-Windows-Sysmon/Operational. Validate before restarting the agent and verify reconnection.
5. Correlate a normal interactive sign-in and whoami.exe or hostname.exe with source records and indexed data. Filter by agent.name, channel, event ID, record ID and UTC window. Check Security 4624 and Sysmon 1 separately. An alert-only index may omit benign events. Record missing evidence explicitly. Verify both agents live in Dashboard and redact personal fields before export.

### Sysmon acceptance

Check the installed service and the enabled Microsoft-Windows-Sysmon/Operational channel independently. Verify a process creation record for each observed benign executable after the agent reconnects. Record only UTC, channel, event ID, record ID, executable basename, agent ID and indexed timestamp. Exclude raw command lines, account identifiers and enrollment artifacts. Preserve existing Security, System and Application filters during XML edits. Restore the saved configuration if validation or startup fails.
