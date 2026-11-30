# Detection: Encoded PowerShell Command-Line Indicators

## Objective

Identify PowerShell process executions that include common encoded-command switches.

## ATT&CK Context

- [T1059.001 – Command and Scripting Interpreter: PowerShell](https://attack.mitre.org/techniques/T1059/001/)

Encoded command-line content can obscure the command being executed. Encoding alone does not establish malicious intent.

## KQL Example

```kql
process.name: "powershell.exe" and process.command_line: "*-enc*"
```

Depending on command-line formatting, consider testing a second query for the longer switch:

```kql
process.name: "powershell.exe" and process.command_line: "*-encodedcommand*"
```

## Validation

- Confirm that process telemetry is ingested.
- Confirm that `process.name` and `process.command_line` are populated.
- Inspect the full command line and parent process.
- Decode the payload only in a safe, controlled analysis workflow.
- Determine whether the command actually executed successfully.

## Evidence Note

The supplied screenshot `Encoded_Powershell_command.png` shows a command-not-found error after the encoded command was entered. It demonstrates an attempted test and an execution error, not successful encoded-payload execution. The screenshot `encoded_powershell_kql_query.png` shows a query and returned documents, but the visible results include Elastic Engine lifecycle messages; it does not independently confirm a malicious encoded PowerShell process.
