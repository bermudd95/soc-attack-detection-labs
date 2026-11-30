# Event Correlation with EQL

## Purpose

EQL can express an ordered sequence of event types. The example below is a starting point for testing whether encoded PowerShell process activity, scheduled-task process activity, and failed authentication events occur on the same host.

## Example Sequence

```eql
sequence by host.id with maxspan=10m
  [process where process.name == "powershell.exe" and process.command_line like "*-enc*"]
  [process where process.name == "schtasks.exe"]
  [authentication where event.code == "4625"]
```

## Validation Requirements

- Confirm that all three event categories are available in the selected Elastic data view.
- Confirm that `host.id` is populated consistently across the relevant event sources.
- Confirm that the authentication event is mapped to the `authentication` category.
- Adjust the `maxspan` based on the lab's actual event timing.
- Validate the syntax against the deployed Elastic version and the EQL editor.

## Interpretation

A matching sequence indicates that the specified event patterns occurred in the defined order on the same host within the time window. It does not, on its own, prove malicious intent or successful compromise. Review the underlying events and context before escalating.
