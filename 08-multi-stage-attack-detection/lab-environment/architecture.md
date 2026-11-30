# Lab Environment and Architecture

## Virtual Machine Roles

The lab is organized around three Windows Server virtual machines.

| System | Role | Responsibilities |
|---|---|---|
| Attacker Windows VM | Attack source | Runs the controlled authentication and command-execution simulations |
| Victim Windows VM | Target | Receives the simulated activity and produces endpoint/security telemetry |
| Security Windows VM | Monitoring / SIEM | Hosts the Elastic dashboard and Kibana investigation interface |

## Telemetry Flow

1. The attacker VM generates the activity being tested.
2. The victim VM records relevant Windows authentication and endpoint events.
3. Elastic Agent collects configured telemetry from the monitored endpoint.
4. The Elastic environment makes the collected events available for search and investigation in Kibana.

The supplied Fleet screenshot shows one Elastic Agent with a **Healthy** status. It confirms agent health for the host displayed in that screenshot; it does not independently establish that all three virtual machines were enrolled or that every event source was collected.

## Data Sources and Event Types

The detection examples in this project refer to the following data:

- Windows Security Event ID 4625: failed logon.
- Process command-line telemetry: PowerShell and `schtasks.exe` execution.
- Sysmon Event ID 3: network connection, if Sysmon is installed and configured to collect it.
- Elastic Agent / Fleet status: agent enrollment and health.

Actual availability depends on the installed integrations, Windows audit policy, Sysmon configuration, Elastic Agent policy, and data-view mappings.

## Validation Checklist

- [ ] Confirm the three VM roles and hostnames.
- [ ] Confirm Elastic Agent enrollment on the endpoint(s) being monitored.
- [ ] Confirm Windows Security events are being ingested.
- [ ] Confirm process command-line fields are populated.
- [ ] Confirm Sysmon Event ID 3 is collected before using the network query.
- [ ] Record the actual Elastic data stream and data view used during investigation.
