# Wazuh All-in-One deployment

Target SOC-SRV on Ubuntu 24.04 LTS. Wazuh Manager, Indexer and Dashboard target 4.14.11; the assistant selects Filebeat 7.10.2. The locally staged assistant from https://packages.wazuh.com/4.14/wazuh-install.sh has SHA-256 562387455E91B7BAD06E7CB6FB21FC1CC3666C7E4DCE7500C93C5286785EBF35. Record installed package revisions after deployment.

- Verify guest CPU, memory, storage, package integrity and UFW. Review the simulated Ubuntu upgrade for removals before applying security and kernel updates. Reboot cleanly if needed and verify the running kernel.
- Maintain VMnet1 and use the approved temporary VMnet8 NIC only for official Ubuntu and Wazuh traffic. Keep UFW enabled throughout. Prevent the NAT NIC from connecting at startup.
- Run the verified assistant with all-in-one mode and restricted permissions on the working directory, logs and generated credentials. Keep private artifacts off Git.
- Verify Manager, Indexer, Dashboard and Filebeat, then inspect package versions, listener bindings and errors. Keep the Indexer and API inaccessible from the host and NAT. Permit HTTPS only from the Windows host on the VMnet1 interface. Verify the Dashboard certificate against its issuer or verified fingerprint before signing in.
- Disconnect VMnet8 after maintenance or on a blocking failure. Verify IPv4 and IPv6 routing, UFW, all four services and host-only HTTPS again. Service acceptance is pending.

[Official quickstart](https://documentation.wazuh.com/current/quickstart.html) · [Wazuh 4.14.11](https://documentation.wazuh.com/current/release-notes/release-4-14-11.html)

The initial install completed and all four units were active after NAT disconnect. Resolve the Dashboard certificate via server.ssl.certificate from opensearch_dashboards.yml and inspect only that configuration key. Verify the leaf name, dates and chain against the deployment CA and match its SHA-256 fingerprint to the live host-side connection before signing in. If the leaf SAN covers only loopback, use a loopback SSH tunnel and validate the original certificate and CA. Retrieve the admin password locally from the root-only installation log and store it in a private credential manager. Do not export the installation archive or private keys.

## Reopen Dashboard access

From Windows PowerShell, keep the tunnel open during the session:

```powershell
ssh -N -L 127.0.0.1:8443:127.0.0.1:443 -o ExitOnForwardFailure=yes -o StrictHostKeyChecking=yes -o IdentitiesOnly=yes -i "$env:USERPROFILE\.ssh\soc-homelab-ed25519" socadmin@192.168.175.134
```

Browse to https://127.0.0.1:8443. Trust only the verified public lab CA in the chosen browser profile or current Windows user store. Its SHA-256 is 6071E577499F441AFEED3F4F72290DC5AF884E5F7B6362FAF12ED52148A44DB2. If imported into the Current User Root store, use the verified CA file to resolve its exact thumbprint and remove that entry after the lab session. Keep the public CA separate from any private keys. Sign out and close the SSH tunnel after use.

Functional acceptance: the default API returned HTTP 200 for GET /manager/status through Dashboard Dev Tools, with no failed items. The independent API TLS probe still reports an IP-name mismatch at 127.0.0.1. This is separate from the verified Dashboard TLS path and has not been remediated.
