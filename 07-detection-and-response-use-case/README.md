# Detection & Response Use Case – Credential Abuse Following Phishing

## Overview

This project documents a conceptual security operations use case for identifying possible account compromise after a reported phishing event. It describes how an analyst could correlate phishing-report information with authentication activity, construct useful alert context, and follow a response workflow.

The use case focuses on three connected activities:

1. **Detection design:** define the telemetry and correlation conditions that could indicate credential abuse.
2. **Alert enrichment:** provide analysts with identity, authentication, and phishing context needed to validate the alert.
3. **Response planning:** outline investigation, containment, escalation, recovery, and post-incident documentation considerations.

**Implementation status:** This is a conceptual design. It does not include a deployed SIEM rule, production telemetry, an executed response, or measured detection results. Correlation windows and thresholds are proposed tuning parameters, not empirically validated values.

## Threat Scenario

A user reports a suspicious email or an email security control identifies a phishing message. An attacker may subsequently attempt to use credentials obtained through that phishing activity.

Potential indicators include:

- A successful authentication from a new or unusual location, device, or network.
- Repeated failed authentication attempts followed by a successful login.
- Authentication activity shortly after the phishing report or message delivery.
- Additional suspicious account activity after authentication.

No single indicator proves that credentials were stolen or that an account was compromised. The detection should combine available evidence and direct analysts to validate the activity.

## Project Structure

```text
07-detection-and-response-use-case/
├── README.md
├── detection/
│   ├── detection-use-case.md
│   └── correlation-logic.md
├── analyst/
│   ├── alert-context.md
│   └── response-actions.md
└── references/
    └── data-requirements.md
```

## Detection Design

The proposed detection correlates:

- A phishing report or email security event associated with a user.
- Authentication events for the same user identity.
- Context such as authentication result, timestamp, source IP, location, device, application, and MFA outcome, when available.

A configurable time window is used to associate the phishing event with subsequent authentication activity. A new location or device, or failed attempts preceding a successful authentication, may increase investigative priority. These signals should be tuned to the organization's identity platform and normal user behavior.

See [`detection/correlation-logic.md`](detection/correlation-logic.md) for the conceptual sequence and tuning considerations.

## Analyst Workflow

1. Validate the phishing report or email security event.
2. Confirm that the phishing and authentication records refer to the same user identity.
3. Review authentication results, timestamps, source IPs, location, device, application, and MFA details.
4. Compare the activity with known user behavior and other available identity or endpoint telemetry.
5. Determine whether the event warrants escalation or containment under the organization's incident response procedures.
6. Record the evidence, decisions, actions, and outstanding uncertainties.

## Response Considerations

Depending on the evidence, authorized response actions may include password reset, session or refresh-token revocation, temporary account restriction, endpoint investigation, and escalation to the incident response team.

These are recommended actions in a hypothetical workflow. This project does not claim that any account was compromised or that containment actions were executed.

## Skills Demonstrated

- Security detection use-case design.
- Identity and authentication telemetry analysis concepts.
- Phishing-to-authentication event correlation.
- Alert enrichment and analyst workflow design.
- Incident response planning and escalation criteria.
- Technical documentation and false-positive considerations.

## Scope and Limitations

- Conceptual design only; no SIEM-specific query or deployed detection is included.
- No production logs, real user accounts, or actual phishing campaign data are included.
- The correlation window and thresholds require validation against the target environment.
- A user report of phishing does not establish that credentials were submitted or harvested.
- A suspicious authentication event does not independently establish account compromise.
- Response actions require appropriate authorization and should follow the organization's policies and change-control requirements.

## Intended Audience

SOC analysts, detection engineers, security operations teams, and security engineering reviewers evaluating a proposed post-phishing credential-abuse detection workflow.
