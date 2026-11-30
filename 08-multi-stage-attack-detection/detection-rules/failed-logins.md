# Detection: Windows Failed Logon Attempts

## Objective

Identify failed Windows logon events that may indicate password guessing, brute-force activity, misconfiguration, or legitimate user error.

## Relevant Event

- Windows Security Event ID: `4625`
- Common event description: An account failed to log on.

## KQL Example

```kql
event.code: "4625"
```

This query searches for failed-logon events in the selected data view. Confirm that `event.code` is populated as expected in the environment.

## Investigation Fields

Where available, review:

- `@timestamp`
- `host.name`
- `user.name`
- `source.ip`
- `event.outcome`
- `winlog.event_data.LogonType`
- `winlog.event_data.Status`
- `winlog.event_data.SubStatus`

Field availability and exact mappings depend on the Windows integration and ingest pipeline.

## Analyst Considerations

1. Determine whether failures target one account or multiple accounts.
2. Identify the source host or IP address.
3. Review the time interval and frequency of attempts.
4. Look for a subsequent successful logon for the same account and source.
5. Compare the activity with expected administrative or user behavior.

A series of failed logons is an indicator for investigation, not proof of compromise. A brute-force classification should be supported by attempt volume, pattern, source, and context.
