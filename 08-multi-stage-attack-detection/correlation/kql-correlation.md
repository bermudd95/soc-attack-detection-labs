# Cross-Event Review with KQL

## Purpose

KQL can filter a data view for multiple indicators of interest. A combined Boolean query is useful for broad investigation, but it does **not** establish event order or prove that the events belong to one attack chain.

## Example Query

```kql
(
  process.name: "powershell.exe" and process.command_line: "*-enc*"
)
or
(
  process.name: "schtasks.exe"
)
or
(
  event.code: "4625"
)
or
(
  process.name: "powershell.exe" and event.provider: "Microsoft-Windows-Sysmon" and event.code: "3"
)
```

## Analyst Workflow

1. Run the query over a defined time range.
2. Add `host.name`, `user.name`, `@timestamp`, and relevant process/network fields to the results.
3. Filter or group by host and account.
4. Review each event's raw details.
5. Build the timeline from actual timestamps.
6. Record which stages are confirmed, suspected, or not observed.

## Important Limitation

This query is an aggregation of indicators. It is not a sequence rule. Use EQL or another correlation mechanism when ordered event relationships need to be tested.
