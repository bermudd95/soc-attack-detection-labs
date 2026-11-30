# Multi-Stage Attack Simulation

## Purpose

This document describes the behaviors included in the controlled lab scenario. The commands are examples from the supplied project notes. Their presence in this document does not prove that each action completed successfully.

## Attack-Chain Stages

### 1. PowerShell Execution

**ATT&CK mapping:** [T1059.001 – PowerShell](https://attack.mitre.org/techniques/T1059/001/)

Example command:

```powershell
powershell -ExecutionPolicy Bypass -Command "whoami"
```

**Expected telemetry:** A process-creation event containing the PowerShell executable and command line, assuming process telemetry is configured.

### 2. Encoded PowerShell Attempt

**ATT&CK context:** PowerShell execution (T1059.001); encoding is an obfuscation characteristic.

Example from the original lab notes:

```powershell
powershell -enc SQBFAFgAIAAoACcAaABlAGwAbABvACcAKQA=
```

**Evidence qualification:** The supplied screenshot named `Encoded_Powershell_command.png` shows a command-not-found error (`hullo` was not recognized). Therefore, the current evidence does not demonstrate successful execution of the encoded content. Treat this as an attempted encoded-command execution and a detection-test opportunity.

### 3. Scheduled-Task Creation Attempt

**ATT&CK mapping:** [T1053.005 – Scheduled Task](https://attack.mitre.org/techniques/T1053/005/)

Example command from the original notes:

```powershell
schtasks /create /tn "Updater" /tr "cmd.exe" /sc minute /mo 5
```

**Expected telemetry:** Process creation for `schtasks.exe`; depending on audit configuration, Windows task-scheduler operational events may provide additional evidence.

Do not report persistence as confirmed unless the command's success or the created task is verified.

### 4. Repeated Failed Authentication Attempts

**ATT&CK mapping:** [T1110 – Brute Force](https://attack.mitre.org/techniques/T1110/)

The supplied screenshot shows repeated `runas` attempts that returned error 1326, indicating that the username or password was incorrect. The Elastic screenshot shows Windows events with the message “An account failed to log on.”

This supports failed-authentication activity. The screenshots alone do not establish a successful compromise or prove that the attempts constituted a sustained automated brute-force campaign.

### 5. PowerShell-Initiated HTTP Request

**ATT&CK context:** [T1071.001 – Web Protocols](https://attack.mitre.org/techniques/T1071/001/) may be relevant when web protocols are used for command-and-control.

Command from the original notes:

```powershell
powershell -Command "Invoke-WebRequest http://g00gle.c0m"
```

An HTTP request initiated by PowerShell can be suspicious and merits investigation. A single web request does not, by itself, establish command-and-control. Validate the process event, network connection, destination, response, and surrounding activity before making that classification.

## Attack-Flow Summary

The intended sequence is:

PowerShell execution → encoded-command attempt → scheduled-task attempt → failed authentication activity → PowerShell network request

The actual sequence and success of each stage must be confirmed using timestamped endpoint and authentication events.
