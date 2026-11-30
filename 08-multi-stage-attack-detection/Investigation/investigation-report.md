# Investigation Report: Windows Multi-Stage Activity

## Executive Summary

A controlled Windows lab scenario was used to generate and review authentication and endpoint activity in Elastic. The supplied evidence shows repeated failed authentication attempts and Windows failed-logon events visible in Kibana. The lab notes describe additional PowerShell, scheduled-task, and network activity; however, the current screenshots do not independently verify successful execution of every stage.

## Environment

The documented architecture consists of:
- Attacker Windows VM
- Victim Windows VM
- Security Windows VM hosting the Elastic dashboard

See [`../lab-environment/architecture.md`](../lab-environment/architecture.md).

## Evidence-Based Findings

### 1. Failed Authentication

The screenshot `brute_force_attack_attempts.png` shows repeated `runas` attempts returning error 1326 (username or password incorrect).

The screenshot `brute_force_kql_query.png` shows a Kibana search for `event.code:"4625"` and documents whose messages state that an account failed to log on.

**Assessment:** Failed authentication activity is supported by the supplied screenshots. The screenshots do not establish successful account compromise or, by themselves, prove a sustained automated brute-force campaign.

### 2. Elastic Agent Status

The screenshot `confirmed_connection_via_elastic_dashboard.png` shows Fleet with one agent in a Healthy state.

**Assessment:** The screenshot supports that the displayed agent was healthy at the time captured. It does not demonstrate successful attacker-to-victim access or prove that all three VMs were enrolled.

### 3. Encoded PowerShell Attempt

The screenshot `Encoded_Powershell_command.png` shows an encoded PowerShell command followed by a command-not-found error.

**Assessment:** The screenshot documents an attempted test that did not execute as intended. It should not be cited as proof of successful encoded PowerShell execution.

### 4. Other Scenario Stages

The lab notes describe scheduled-task creation and a PowerShell HTTP request. The supplied screenshots do not clearly show successful task creation or the resulting network event.

**Assessment:** These stages remain scenario-reported and require supporting event records or screenshots before being treated as confirmed findings.

## Timeline

The original notes include a five-minute illustrative timeline. No timestamped event export was included to validate those exact times. Replace this section with actual event timestamps before using the report as a completed incident timeline.

| Stage | Current evidence status |
|---|---|
| Failed authentication attempts | Visible in supplied screenshots |
| Successful authentication / access | Described in scenario notes; successful event not shown in supplied screenshots |
| PowerShell execution | Command examples documented; event-level proof should be attached |
| Encoded PowerShell | Screenshot shows an execution error |
| Scheduled-task creation | Command documented; successful creation not shown |
| PowerShell network activity | Command documented; network event not shown |

## Impact Assessment

The supplied evidence is insufficient to determine whether an account was compromised, persistence was established, or command-and-control communication occurred. These conclusions require the relevant successful authentication, process, task-scheduler, and network event records.

## Recommendations

- Review failed logons by account, source, host, and time interval.
- Verify whether any successful logon followed the failures.
- Collect and retain process command-line telemetry.
- Monitor scheduled-task creation and verify task configuration.
- Collect Sysmon network connection events if network-level process attribution is required.
- Correlate events by host, account, and timestamp.
- Preserve raw event details when documenting findings.
- Tune detection logic against benign administrative activity to reduce false positives.

## Conclusion

The lab demonstrates the use of Elastic and Kibana to review Windows authentication telemetry and provides a foundation for multi-event detection. The strongest currently supplied evidence is the failed-authentication activity and the healthy Elastic Agent status. Additional event-level evidence is needed to confirm the remaining attack stages and assess their impact.
