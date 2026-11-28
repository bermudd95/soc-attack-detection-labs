# Detection Use Case – Post-Phishing Credential Abuse

## Objective

Identify authentication activity that may indicate attempted or successful credential abuse following a reported phishing event. The use case is intended to help analysts prioritize investigation by correlating email-security information with identity and authentication telemetry.

## Threat Scenario

A user reports a suspicious email, or an email security control identifies a potentially malicious message. An attacker may attempt to authenticate using credentials obtained through the phishing activity.

The scenario is a hypothesis for detection design. A phishing report alone does not prove that the user interacted with the message, submitted credentials, or that an attacker obtained them.

## Detection Hypothesis

A phishing-related event followed by unusual authentication activity for the same user within a configurable time window may warrant investigation, particularly when one or more additional indicators are present.

Potential supporting indicators:

- Successful authentication from a new or unusual source IP, location, or device.
- Multiple failed authentication attempts followed by a successful authentication.
- Unusual application access or authentication outside the user's normal pattern.
- MFA denial, unexpected MFA approval, or other anomalous MFA activity, if the identity platform records it.
- Subsequent account activity inconsistent with the user's normal behavior.

## Required Data Sources

| Source | Useful fields | Purpose |
|---|---|---|
| Phishing report / email security | User identifier, message ID, sender, recipient, subject, report or detection timestamp, disposition | Establish the phishing-related event and affected user |
| Identity / authentication logs | User identifier, timestamp, result, source IP, application, device, location, MFA result, authentication method | Identify and contextualize authentication activity |
| VPN / endpoint telemetry (if available) | User, device, connection time, source and destination context, device posture | Add context and help distinguish expected remote access from suspicious activity |

Field names vary by product. Normalize user identity and timestamps before correlating records.

## Proposed Detection Conditions

Generate an investigation candidate when:

1. A phishing report or email-security event is associated with a user identity; and
2. One or more authentication events for the same identity occur within a configurable period after the phishing event; and
3. The authentication activity includes at least one suspicious characteristic, such as a new location or device, or failed attempts followed by a successful login.

The detection should retain the underlying events and the reason the alert was generated. If identity matching is ambiguous, the event should be routed for review rather than treated as a confirmed match.

## False Positive Considerations

- Travel or a legitimate change in user location.
- Corporate VPN, secure web gateway, proxy, or mobile carrier egress.
- New device enrollment or device replacement.
- Password resets and account recovery.
- Repeated user entry errors.
- Shared or service accounts, where applicable.
- Delayed phishing reports that occur well after the email was delivered.

## Detection Limitations

- Geolocation derived from an IP address is approximate and may be misleading.
- “New” location or device requires a reliable historical baseline.
- Authentication logs may not include all applications or legacy authentication paths.
- A successful login after failed attempts can have benign explanations.
- The correlation does not prove that the phishing email caused the authentication event.

## Detection Value

Correlating phishing and authentication telemetry can help prioritize suspicious account activity for review. The value depends on data quality, identity matching, baseline quality, and tuning against normal user behavior.

## Status

Conceptual detection use case only. No production rule, query, test dataset, alert execution, or measured detection performance is included in this project.
