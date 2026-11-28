# Response Actions – Potential Credential Abuse

## 1. Initial Triage and Validation

- Review the alert trigger and linked source events.
- Validate the phishing report or email-security event.
- Confirm that the phishing and authentication records refer to the same user.
- Review authentication time, result, source IP, device, application, and MFA context.
- Check for legitimate explanations, including travel, VPN use, device changes, and password recovery.
- Record evidence, timestamps, queries performed, and unresolved questions.

## 2. Scope Assessment

Determine whether:

- Other users received or reported the same phishing message.
- The account has additional suspicious authentication events.
- The account accessed unusual applications or sensitive resources.
- Privileged access, mailbox rules, forwarding, or other account changes are involved.
- Endpoint or network telemetry indicates additional suspicious activity.

Escalate promptly when the account is privileged, multiple users are affected, or there are credible indicators of unauthorized access or data exposure.

## 3. Containment Considerations

Containment actions must be authorized and follow the organization's incident response procedures. Depending on the evidence and available controls, actions may include:

- Resetting the user's credentials.
- Revoking active sessions or refresh tokens.
- Temporarily restricting or disabling the account.
- Requiring MFA re-registration when compromise of an authentication factor is suspected.
- Isolating a potentially compromised endpoint through the approved endpoint response process.
- Blocking malicious infrastructure when supported by evidence and approved change procedures.

A password reset alone may not invalidate existing sessions or tokens. Confirm the identity platform's behavior and revoke sessions when warranted.

## 4. Eradication and Recovery

When compromise is confirmed or sufficiently substantiated:

- Remove unauthorized account changes, persistence mechanisms, or malicious inbox rules.
- Review and remediate affected endpoints as appropriate.
- Restore access using approved identity-verification procedures.
- Require credential and authentication-factor resets when appropriate.
- Monitor the account for recurring suspicious activity.
- Confirm that containment and recovery actions have completed successfully.

## 5. Escalation Criteria

Escalate to the incident response team or designated security lead when:

- Unauthorized access is confirmed or strongly suspected.
- A privileged or high-impact account is involved.
- Lateral movement or access to sensitive resources is suspected.
- Multiple accounts appear affected.
- Data exposure or exfiltration is suspected.
- The analyst cannot confidently determine whether the activity is legitimate.
- Required containment exceeds the analyst's authority.

## 6. Post-Incident Activities

- Maintain a timeline of relevant events and response actions.
- Document the evidence, assessment, impact, decisions, and approvals.
- Record containment, eradication, and recovery outcomes.
- Identify gaps in telemetry, identity controls, user reporting, or detection logic.
- Recommend improvements and track assigned follow-up actions.
- Review whether the detection generated useful context and whether tuning is needed.

## Scope Note

This document describes recommended actions for a hypothetical use case. It does not represent an executed response, confirmed compromise, or production containment activity.
