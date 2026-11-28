# Conceptual Correlation Logic

## Purpose

Describe an implementation-neutral sequence for correlating a phishing-related event with subsequent authentication activity. This document is design guidance, not executable SIEM query language.

## Event Correlation Sequence

```text
Phishing report or email-security event
                 |
                 v
       Normalize affected identity
                 |
                 v
 Find subsequent authentication events
                 |
                 v
       Same identity and time window?
            /          \
          No            Yes
          |              |
     No correlation      v
                  Evaluate authentication
                  context and anomalies
                         |
                         v
                Suspicious indicators?
                    /        \
                  No          Yes
                  |            |
             Retain for      Create an
             baseline /      investigation
             tuning          candidate
```

## Correlation Keys

Preferred correlation key:

- A stable identity identifier, such as the identity provider's immutable user ID.

Secondary fields for validation:

- User principal name or normalized email address.
- Message recipient and reported-by identity.
- Authentication timestamp and phishing report timestamp.

Do not rely on display name alone. Aliases, renamed accounts, shared mailboxes, and duplicate identities can produce incorrect matches.

## Proposed Logic

The following is conceptual pseudocode:

```text
FOR each phishing-related event:
    identify affected_user
    normalize affected_user identifier

    find authentication events where:
        authentication.user_id == affected_user
        AND authentication.timestamp is after phishing_event.timestamp
        AND authentication.timestamp is within configured_window

    evaluate each matching authentication event for:
        unfamiliar source IP or location
        unfamiliar device
        failed attempts preceding successful authentication
        unusual application or authentication method
        anomalous MFA outcome

    IF matching authentication activity
       AND at least one configured risk indicator:
        create investigation candidate
        include linked phishing and authentication evidence
```

## Tuning Considerations

The time window and anomaly conditions must be validated for the environment. A short window may miss delayed reporting or delayed attacker activity; a long window may create unrelated correlations.

Potential tuning inputs:

- Typical delay between message delivery, user report, and security-team triage.
- Identity provider log latency and event completeness.
- User travel patterns and corporate egress IP ranges.
- Device enrollment and replacement patterns.
- Normal failed-authentication rates.
- MFA methods and expected authentication flows.

Do not publish a threshold as an observed performance result unless it has been tested against representative data.

## Alert Deduplication

Consider grouping repeated events by affected identity and related phishing event to avoid creating a separate alert for every authentication attempt. Preserve individual event timestamps and source details so analysts can reconstruct the sequence.

## Required Alert Evidence

At minimum, retain:

- Phishing event identifier and timestamp.
- Affected user identity and identity-matching method.
- Authentication event identifiers and timestamps.
- Authentication result and application.
- Source IP and available location context.
- Device and MFA context, when available.
- Exact conditions that caused the alert.
- Data gaps or unavailable fields.

## Implementation Notes

A production implementation would require mapping these concepts to the organization's actual email-security and identity-provider schemas, validating the join logic, testing false positives, and documenting change control. No specific SIEM query is provided because no target platform or schema was supplied.
