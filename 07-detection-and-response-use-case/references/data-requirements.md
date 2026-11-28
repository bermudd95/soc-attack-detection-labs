# Data Requirements and Assumptions

## Purpose

Document the telemetry assumptions behind the conceptual post-phishing credential-abuse use case.

## Minimum Data Requirements

### Phishing or Email-Security Event

- Event or message identifier.
- Affected recipient identity.
- Event type (user report, security detection, or analyst-confirmed phishing).
- Relevant timestamp, with its meaning documented.
- Message disposition or investigation status, when available.

### Authentication Event

- Stable user identifier.
- Timestamp and time zone.
- Authentication result.
- Source IP address.
- Application or resource.
- Device context, when available.
- MFA result and authentication method, when available.

## Data Quality Assumptions

- Timestamps are normalized to a common time standard.
- User identifiers can be consistently mapped across email and identity systems.
- Event ingestion delays are understood.
- The organization can distinguish message delivery time from user-report or detection time.
- Missing fields are treated as unknown, not as evidence that an event did not occur.

## Environmental Dependencies

The design assumes access to email-security or phishing-report data and identity-provider authentication logs. VPN, endpoint, device posture, and application audit logs can improve investigation context but may not be available in every environment.

## Privacy and Access

Analysts should access only the user and event information required for the investigation, following organizational privacy, retention, and access-control requirements.

## Limitations

No actual telemetry schema, production dataset, SIEM platform, correlation threshold, or baseline was supplied with this project. Field mappings and tuning parameters must be validated before implementation.
