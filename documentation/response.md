# Analyst response notebook

### Reusable case record

Copy this section per case. Record ID, owner, UTC range, affected agent, source, integrity hash of private export, query and evidence references. Keep originals read-only with access history. Record event time separately from receipt time, timezone and clock uncertainty. Redact identities and commands in shared copies.

1. Triage source reliability and impact. Low means explained and scoped, medium means unexplained activity, high means credible unauthorized access or privilege, critical means confirmed ongoing material impact. Record confidence separately.
2. Build an ordered timeline. Test a benign alternative against identity, change history and linked telemetry. Document missing evidence and affected peers.
3. Obtain approval for containment. Preserve management access and originals. Record decisions, eradication, rollback, recovery tests and owner sign-off.
4. Record outcome, unresolved questions, cleanup, tuning and review date. Reopen on contradictory evidence.

### IR-001 · SSH anomaly review · real alert

[EV-LIN reviewed input](../automation/ev-lin.json) / HUNT-001 / UC-02. On 2026-12-04 at 06:55:42 UTC the Linux journal recorded accepted public key authentication. At 06:55:44.909 UTC Wazuh recorded rule 5715 for LIN-ENDPOINT. The reported verification session explains the successful login. HUNT-001 returned exactly one match in the 11-minute window. No failure sequence is established. The 2.909 s difference between timestamps includes clock and precision effects and is not measured indexing latency.

Low severity, moderate confidence in authorized activity. Retain the sanitized event and verify source identity privately if disputed. No containment, eradication or recovery action taken. If the owner denies the login, preserve the session trail, request key revocation and verify access with a replacement key. Do not suppress all successful logins.

### IR-002 · Privileged editor · tabletop

Synthetic DET-004 / HUNT-002. T+0 a fixture represents sudo to root with visudo. T+5 min is a proposed ticket check, not an observed change. Medium pending actor and diff verification. The editor may have exited without writing. Preserve sudo journal, ticket and FIM context. Escalate high on unauthorized policy expansion. With approval isolate the affected account, restore reviewed policy via console and validate with visudo syntax checks and a separate administrative session. No changes made. Track editor invocation separately from evidence of a write.

### IR-003 · Integrity change · tabletop

Synthetic DET-006 / HUNT-004 / UC-06. T+0 add, T+1 modify and T+2 delete describe relative fixture order only. No guest file was touched. A missing policy file would merit high priority. Compare FIM history and package transactions with approved hashes. Atomic replacement is an alternative. Preserve copies and permissions, restrict access if unauthorized, restore a trusted version and verify syntax, owner, baseline and next scan. No containment executed. Add actor data before attributing drift.
