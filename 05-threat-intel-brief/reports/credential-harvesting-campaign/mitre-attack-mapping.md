# MITRE ATT&CK Mapping: Credential-Harvesting Scenario

## Purpose

This document maps the behaviors described in the credential-harvesting scenario to MITRE ATT&CK. It distinguishes the primary phishing behavior from conditional techniques that would require additional evidence.

## Technique Mapping

| ATT&CK ID | Technique | Relevance to scenario | Evidence status |
|---|---|---|---|
| [T1566.002](https://attack.mitre.org/techniques/T1566/002/) | Phishing: Spearphishing Link | A deceptive email directs a recipient to a link intended to initiate credential theft. | Core scenario behavior; not validated against an actual email artifact |
| [T1056.003](https://attack.mitre.org/techniques/T1056/003/) | Input Capture: Web Portal Capture | Relevant if a counterfeit or compromised web portal captures credentials entered by the user. | Conditional; the supplied files do not establish that a specific portal was deployed or received credentials |
| [T1078](https://attack.mitre.org/techniques/T1078/) | Valid Accounts | Could apply if stolen credentials are subsequently used to access legitimate services. | Follow-on possibility only; no successful authentication is documented |

## Analyst Interpretation

### T1566.002 — Phishing: Spearphishing Link

The scenario's initial delivery mechanism is a deceptive email containing a link. Analysts would validate this behavior using the original message, headers, URL reputation, email gateway records, and recipient reports.

### T1056.003 — Input Capture: Web Portal Capture

This technique should not be assigned solely because a phishing email links to a fake login page. The mapping is most defensible when there is evidence that a web portal was configured or modified to capture submitted credentials. The original archive contains no page source, web telemetry, or credential-submission evidence, so this remains conditional.

### T1078 — Valid Accounts

The use of stolen credentials against a legitimate service would represent a possible follow-on action. It should be mapped only if authentication or other telemetry supports account use. A phishing email or user click does not prove that an account was compromised.

## Detection Opportunities

- Email gateway: sender anomalies, impersonation, URL reputation, and message-delivery scope.
- Secure web gateway or DNS: access to newly observed or suspicious domains.
- Identity provider: unfamiliar devices, atypical geolocation, anomalous authentication patterns, and unusual MFA activity.
- SaaS audit logs: suspicious mailbox rules, OAuth grants, session changes, and unusual data access.

## Mapping Limitations

ATT&CK describes adversary behavior; it is not proof that the behavior occurred in a particular incident. This mapping is scenario-based and should be updated if original email artifacts, web logs, identity logs, or other evidence become available.
