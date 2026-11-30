# Multi-Stage Attack Detection & Incident Investigation Lab

## Overview

This project documents a controlled Windows-based attack simulation and SIEM investigation using Elastic Security. The lab focuses on collecting endpoint telemetry, identifying suspicious authentication and process activity, and reviewing related events in Kibana.

The documentation distinguishes between:
- **Observed evidence:** activity visible in the supplied screenshots and query examples.
- **Scenario-reported activity:** actions described in the lab notes but not independently demonstrated by the supplied screenshots.
- **Detection logic:** example KQL/EQL queries that require validation against the fields and event data available in the deployed Elastic environment.

This distinction is important: a detection query or a dashboard panel is not, by itself, proof that a particular attack stage occurred.

## Lab Architecture

The lab uses three Windows Server virtual machines:

| Virtual machine | Role | Purpose |
|---|---|---|
| Attacker Windows VM | Attacker | Generates the simulated attack activity |
| Victim Windows VM | Target endpoint | Receives the simulated activity and generates endpoint/security telemetry |
| Security Windows VM | SIEM / monitoring host | Hosts the Elastic dashboard and supports investigation in Kibana |

Elastic Agent is used to collect endpoint telemetry from the monitored Windows environment. The supplied Fleet screenshot shows one agent in a **Healthy** state. Confirm the enrolled host and agent policy in the live environment before describing the exact endpoint coverage.

See [`lab-environment/architecture.md`](lab-environment/architecture.md).

## Objectives

- Generate controlled Windows authentication and process activity.
- Collect endpoint and security events with Elastic Agent.
- Use Elastic Security and Kibana to search and review telemetry.
- Develop KQL queries for individual suspicious behaviors.
- Explore event correlation using KQL and EQL.
- Document investigation findings, evidence limitations, and defensive recommendations.

## Scenario Summary

The lab materials describe the following activity:

1. PowerShell command execution.
2. An encoded PowerShell command attempt.
3. Scheduled-task creation as a persistence simulation.
4. Repeated failed authentication attempts.
5. A PowerShell-initiated HTTP request.

The scenario notes also describe successful access after repeated authentication failures. The screenshots currently included provide visible evidence of repeated failed `runas` attempts and Windows authentication-failure events in Elastic. They do **not** show the successful authentication event, successful scheduled-task creation, or the result of the HTTP request. The encoded PowerShell screenshot shows a command-not-found error; it should not be represented as successful encoded-payload execution.

## Detection Content

| Detection / investigation area | Primary telemetry | Documentation |
|---|---|---|
| Failed authentication | Windows Security Event ID 4625 | [`detection-rules/failed-logins.md`](detection-rules/failed-logins.md) |
| Encoded PowerShell indicators | Process command-line telemetry | [`detection-rules/encoded-powershell.md`](detection-rules/encoded-powershell.md) |
| Scheduled-task activity | Process telemetry for `schtasks.exe` | [`detection-rules/scheduled-task.md`](detection-rules/scheduled-task.md) |
| PowerShell network activity | Sysmon network connection telemetry, where configured | [`detection-rules/network-activity.md`](detection-rules/network-activity.md) |
| Cross-event review | KQL and EQL | [`correlation/`](correlation/) |
| Analyst dashboard | Kibana panels | [`dashboard/attack-chain-dashboard.md`](dashboard/attack-chain-dashboard.md) |

## Investigation Workflow

1. Confirm the host, time range, and relevant data view.
2. Review authentication and endpoint events.
3. Validate whether each query returns the expected event type and fields.
4. Correlate activity by host and timestamp; do not infer a sequence from unrelated events.
5. Separate confirmed observations from hypotheses.
6. Document scope, impact, and evidence gaps.
7. Recommend containment or hardening actions appropriate to the confirmed findings.

## Evidence Inventory

The [`screenshots/`](screenshots/) directory contains the original screenshots supplied with this project. A guide to what each image supports—and what it does not establish—is in [`evidence/README.md`](evidence/README.md).

## MITRE ATT&CK References

The techniques below are relevant to the behaviors the lab attempts to simulate. A mapping describes the behavior being tested; it does not establish that the technique was successfully executed.

| Behavior | ATT&CK technique |
|---|---|
| PowerShell execution | [T1059.001 – PowerShell](https://attack.mitre.org/techniques/T1059/001/) |
| Scheduled task creation | [T1053.005 – Scheduled Task](https://attack.mitre.org/techniques/T1053/005/) |
| Brute-force behavior | [T1110 – Brute Force](https://attack.mitre.org/techniques/T1110/) |
| Web protocol use, if used for C2 | [T1071.001 – Web Protocols](https://attack.mitre.org/techniques/T1071/001/) |

Encoded PowerShell is treated here as an execution/obfuscation indicator, not as a separate ATT&CK technique. An outbound HTTP request alone is not sufficient to confirm command-and-control.

## Skills Practiced

- Windows endpoint telemetry review
- Elastic Agent and Fleet visibility
- Elastic Security / Kibana investigation
- KQL query development
- EQL sequence logic
- Authentication-event analysis
- Process and network-event review
- MITRE ATT&CK mapping
- Evidence-based incident documentation

## Limitations and Next Steps

- Verify that the screenshots and event records correspond to the three-VM architecture described above.
- Capture the successful authentication event if the scenario achieved successful access.
- Re-run the encoded PowerShell test with a known benign command and capture the process event; the current screenshot records an execution error.
- Capture evidence of scheduled-task creation and the resulting task state.
- Capture the PowerShell network event and destination details. Do not label it C2 unless the evidence supports command-and-control behavior.
- Validate all field names and event mappings against the actual Elastic data view before treating the example queries as production-ready detections.
- Add timestamps, host identifiers, and event details from the underlying records to the final investigation timeline.

## Author

Danny Bermudez

[Back to the main repository](https://github.com/bermudd95/soc-attack-detection-labs)
