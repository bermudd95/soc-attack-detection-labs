# Investigation Dashboard: Multi-Stage Activity

## Purpose

The dashboard is intended to give an analyst a consolidated view of authentication, process, and network events relevant to the lab scenario.

## Suggested Panels

### Failed Logons
Display Windows Security Event ID 4625 over time, with breakdowns by host, account, and source where those fields are available.

### PowerShell Process Activity
Display PowerShell process executions and command-line details. Highlight encoded-command switches for review.

### Scheduled-Task Process Activity
Display `schtasks.exe` executions and relevant command-line arguments. Validate successful task creation separately.

### PowerShell Network Connections
Display network connection events associated with PowerShell. This panel depends on network telemetry being collected and correctly mapped.

### Correlated Events
Display events returned by the KQL investigation query or EQL sequence rule. Distinguish raw events from generated alerts.

## Analyst Workflow

1. Select a defined investigation time range.
2. Identify unusual activity in the authentication and process panels.
3. Filter to the relevant host and account.
4. Review raw event details and timestamps.
5. Correlate activity across panels.
6. Document confirmed findings and unresolved questions.

## Evidence Qualification

The supplied `Dashboard_view.png` shows a dashboard with event visualizations, but the labels and underlying panel configurations are not sufficiently visible to verify every panel's data source or detection logic. Treat it as a dashboard screenshot, not proof that every listed detection fired.
