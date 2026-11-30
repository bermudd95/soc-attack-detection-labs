# Evidence Guide

This directory maps the supplied screenshots to the claims they support.

| Screenshot | What it visibly supports | What it does not establish |
|---|---|---|
| `brute_force_attack_attempts.png` | Repeated `runas` attempts returned error 1326 for incorrect credentials | Successful access, automated brute-force tooling, or compromise |
| `brute_force_kql_query.png` | Kibana query for `event.code:"4625"` returned Windows failed-logon messages | Successful authentication or malicious attribution |
| `confirmed_connection_via_elastic_dashboard.png` | One Elastic Agent is shown as Healthy in Fleet | Attacker-to-victim connection or enrollment of all three VMs |
| `Encoded_Powershell_command.png` | An encoded PowerShell command was attempted and resulted in a command-not-found error | Successful encoded command execution |
| `encoded_powershell_kql_query.png` | Kibana query for a command-line pattern returned documents | That all returned documents are encoded PowerShell executions; visible results include Elastic Engine lifecycle messages |
| `verifying_sysmon_logs_on_elastic.png` | Kibana shows events filtered by a Microsoft-Windows-Sysmon provider | That the specific network event or attack stage was observed |
| `Dashboard_view.png` | A Kibana dashboard with visualizations exists | The exact source and validity of every panel |
| `adding_agent_on_powershell.png` | PowerShell commands were used during Elastic Agent setup | Successful enrollment by itself; use the Fleet status screenshot for the visible health evidence |

## Evidence Improvements to Capture

1. Successful Windows logon event corresponding to the scenario, if access was achieved.
2. Process-creation event showing the relevant PowerShell command line and host.
3. Successful scheduled-task creation event and task details, if persistence was achieved.
4. Sysmon Event ID 3 or equivalent network event showing the PowerShell process and destination.
5. Raw event details and timestamps for the events used in the final correlation sequence.
6. Screenshots showing the three-VM hostnames and their roles, without exposing credentials, tokens, or other sensitive data.
