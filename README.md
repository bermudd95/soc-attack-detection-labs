# SOC Attack Detection & Incident Response Labs

## Overview

Structured collection of hands-on labs focused on SOC-style investigation, detection practice, and incident documentation. Work is educational and sandbox-based—not claims about production environments.

Each lab folder is meant to show a specific analyst skill (log review, phishing triage, SIEM queries, intel synthesis, or risk reporting) with notes and artifacts a reviewer can open quickly.

## Portfolio objectives

- Practice alert triage, log analysis, and written investigation notes
- Map activity to MITRE ATT&CK where it helps prioritization
- Draft detection queries and document their limits
- Turn public advisories into short defensive briefs
- Use light data analysis for awareness / human-risk exercises

## Lab index

Folder numbers are historical; some IDs were reserved and never filled. Use the table below rather than assuming a continuous 00–09 sequence.

| Folder | Topic | Notes |
| --- | --- | --- |
| `00` | SOC case study | Foundational investigation framing |
| `01` | SSH brute-force detection | Linux auth log analysis |
| `02` | Phishing live response | Email / indicator triage |
| `05` | Threat intelligence brief | See also standalone [cti-threat-intelligence-brief](https://github.com/bermudd95/cti-threat-intelligence-brief) |
| `06` | Threat analysis (CISA-style) | Advisory interpretation |
| `07` | Detection & response use case | Multi-signal workflow notes |
| `08` | Multi-stage attack detection | Elastic / Sysmon oriented; deeper write-up also in [elastic-siem-attack-lab](https://github.com/bermudd95/elastic-siem-attack-lab) |
| `09` | Phishing risk assessment | Spreadsheet / narrative scenario; **relational SQL sample** lives in [phishing-risk-data-analytics](https://github.com/bermudd95/phishing-risk-data-analytics) (10 users, 25 events) |

Related standalone repos: [Blackridge SIEM Lab](https://github.com/bermudd95/blackridge-siem-lab), [AWS CloudTrail & GuardDuty IR](https://github.com/bermudd95/aws-cloudtrail-guardduty-incident-response), [mobile-threat-triage](https://github.com/bermudd95/mobile-threat-triage), [apex-intel](https://github.com/bermudd95/apex-intel), [sysmon-edr-threat-hunting](https://github.com/bermudd95/sysmon-edr-threat-hunting).

## Tools (by lab)

Elastic Security, Sysmon, Windows/Linux logs, KQL/EQL, spreadsheets, Python/SQLite in companion repos, public CISA-style advisories, MITRE ATT&CK as a reference language.

## Documentation habit

Where present, labs aim for: scope, environment, method, evidence, findings, limits, and recommendations. Depth varies by exercise.

## Disclaimer

All simulations and investigations were done in controlled or personal lab settings for learning and portfolio use. No unauthorized access to third-party production systems.

## Author

**Danny Bermudez**  
Cybersecurity Professional | U.S. Navy Veteran

[Portfolio](https://soc-seceng-portfolio.vercel.app) · [GitHub](https://github.com/bermudd95)
