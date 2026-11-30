# Detection: Scheduled-Task Creation Activity

## Objective

Identify process activity associated with creating scheduled tasks, which can be used for legitimate administration or persistence.

## ATT&CK Mapping

- [T1053.005 – Scheduled Task](https://attack.mitre.org/techniques/T1053/005/)

## KQL Example

```kql
process.name: "schtasks.exe" and process.command_line: "*/create*"
```

Validate wildcard behavior and field mappings in the deployed Elastic version and data view. If command-line telemetry is unavailable, this query will not provide reliable coverage.

## Investigation

- Review the full command line and parent process.
- Identify the account and host that initiated the process.
- Review the task name, action, trigger, and execution context.
- Correlate with Windows Task Scheduler operational logs where available.
- Verify whether the task was successfully created.

A process invocation is not sufficient to confirm persistence; verify the task's creation and configuration.
