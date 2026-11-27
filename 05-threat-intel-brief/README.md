# Threat Intelligence Analysis

## Overview

This folder contains two portfolio exercises demonstrating how threat information can be assessed, mapped to MITRE ATT&CK, and translated into defensive recommendations.

| Analysis | Focus | Type of work |
|---|---|---|
| [Credential-harvesting campaign](reports/credential-harvesting-campaign/threat-intelligence-brief.md) | Phishing link and credential capture | Scenario-based analysis; no live campaign or victim telemetry is represented |
| [Log4Shell (CVE-2021-44228)](reports/log4shell-cve-2021-44228/threat-intelligence-brief.md) | Apache Log4j remote code execution vulnerability | Public-source vulnerability and threat analysis |

## Methodology

The analyses use a consistent workflow:

1. Define the threat or vulnerability and the scope of the assessment.
2. Separate source-confirmed facts from scenario assumptions and analytical judgments.
3. Map relevant behavior to MITRE ATT&CK only when the technique is supported by the described activity.
4. Identify practical detection opportunities and defensive actions.
5. Record primary references so readers can validate important claims.

## Skills Demonstrated

- Threat intelligence research and synthesis
- Vulnerability analysis and risk communication
- MITRE ATT&CK mapping
- Detection-opportunity development
- Defensive recommendations and technical writing
- Source evaluation and confidence assessment

## Scope and Limitations

The credential-harvesting exercise is a conceptual scenario. The supplied archive did not contain a sample email, captured network traffic, credential-submission evidence, victim telemetry, or a separate original campaign brief. Accordingly, this repository does not claim that a real campaign was observed or that credentials were actually collected.

The Log4Shell report is based on public vendor and government advisories. It is not an assessment of a specific organization's exposure and does not claim that any system was scanned, exploited, or remediated as part of this project.

## Repository Structure

```text
05-threat-intelligence-analysis/
├── README.md
├── reports/
│   ├── credential-harvesting-campaign/
│   │   ├── threat-intelligence-brief.md
│   │   └── mitre-attack-mapping.md
│   └── log4shell-cve-2021-44228/
│       ├── threat-intelligence-brief.md
│       ├── exploitation-analysis.md
│       └── detection-opportunities.md
└── references/
    └── sources.md
```

## References

See [sources.md](references/sources.md) for the primary references used in these analyses.

---

*Educational portfolio material. Not operational threat intelligence, incident findings, or legal/compliance advice.*
