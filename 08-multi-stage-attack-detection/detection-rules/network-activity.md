# Detection: PowerShell-Associated Network Connections

## Objective

Identify network connections associated with PowerShell and investigate whether the activity is expected or suspicious.

## ATT&CK Context

- [T1071.001 – Application Layer Protocol: Web Protocols](https://attack.mitre.org/techniques/T1071/001/) may apply when web protocols are used for command-and-control.

## KQL Example

For environments collecting Sysmon network connection events:

```kql
process.name: "powershell.exe" and event.provider: "Microsoft-Windows-Sysmon" and event.code: "3"
```

The exact provider and field values should be confirmed in the event documents. Sysmon Event ID 3 collection must be enabled in the Sysmon configuration.

## Investigation

- Review the process command line and parent process.
- Identify source host, destination IP, destination port, and timestamp.
- Resolve or enrich the destination domain using approved investigative sources.
- Determine whether the connection was successful and whether a response was received.
- Correlate the connection with preceding process and authentication events.

A PowerShell HTTP request or outbound connection alone does not confirm command-and-control. Use that label only when the surrounding evidence supports C2 behavior.
