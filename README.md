# SOC Attack Detection & Incident Response Labs

## Overview

This repository contains a structured collection of hands-on cybersecurity labs focused on Security Operations Center (SOC) operations, threat detection, security analysis, and incident response.

The projects simulate adversary techniques, investigate security events, analyze endpoint and authentication telemetry, develop detection logic, and document defensive response strategies. They demonstrate practical application of Blue Team methodologies across Windows and Linux environments, SIEM technologies, threat intelligence, and security analytics.

Beyond technical execution, this portfolio emphasizes evidence-based investigation, analytical reasoning, detection development, incident documentation, and communicating security findings in a clear, actionable format.

Each project is organized to demonstrate a specific security concept or analyst responsibility, with supporting documentation, technical findings, and relevant artifacts.

---

## Portfolio Objectives

- Demonstrate practical SOC analyst and Blue Team capabilities through hands-on security investigations and attack simulations.
- Analyze adversary behavior and identify indicators of compromise across endpoint, authentication, and network-related telemetry.
- Develop and evaluate detection logic using SIEM technologies and query languages.
- Apply industry frameworks, including MITRE ATT&CK, to classify adversary techniques and guide defensive analysis.
- Interpret vulnerability advisories and threat intelligence to develop actionable security recommendations.
- Develop incident response documentation, investigation reports, and defensive playbooks.
- Apply data analysis and visualization techniques to identify security trends and assess organizational risk.
- Demonstrate the investigative process from initial detection and alert validation through analysis, documentation, and recommended remediation.

---

## Project Structure

### 00 — SOC Case Study

A foundational security operations case study that introduces investigative scenarios, analytical hypotheses, and structured approaches to security event analysis.

**Skills Demonstrated:**
- Security event analysis
- Investigative methodology
- Evidence-based reasoning
- Incident documentation
- Security findings and recommendations

### 01 — SSH Brute Force Detection

Simulates an SSH brute-force attack against a Linux environment. Examines authentication logs to identify repeated failed login attempts, reconstruct attacker activity, and develop mitigation recommendations.

**Skills Demonstrated:**
- Linux authentication log analysis
- SSH attack simulation
- Brute-force detection
- Attack timeline reconstruction
- Account security and mitigation strategies

### 02 — Phishing Live Response Lab

Investigates a phishing scenario by examining suspicious email characteristics, identifying technical indicators, and documenting appropriate analyst response actions.

**Skills Demonstrated:**
- Phishing email investigation
- Email artifact analysis
- Indicator identification
- Security alert triage
- Evidence collection and documentation

### 03 — Phishing Playbook & Response

Develops a structured phishing incident response playbook covering the major stages of incident handling. Establishes recommended procedures for investigation, containment, eradication, recovery, communication, and post-incident improvement.

**Skills Demonstrated:**
- Incident response planning
- Playbook development
- Phishing containment and remediation
- Incident documentation
- Cross-functional response coordination concepts

### 04 — EDR & Sysmon Detection

Uses Windows Sysmon telemetry and endpoint investigation techniques to examine suspicious host activity, including PowerShell execution. Focuses on process activity, available event data, investigation timelines, and incident reporting.

**Skills Demonstrated:**
- Windows endpoint telemetry analysis
- Sysmon event investigation
- PowerShell activity analysis
- Process and event correlation
- Incident reconstruction

### 05 — Threat Intelligence Brief

Develops a structured threat intelligence brief examining an advanced persistent threat (APT) adversary or campaign. Synthesizes available intelligence into an assessment of adversary behavior, associated techniques, potential organizational impact, and defensive priorities.

**Skills Demonstrated:**
- Threat intelligence research
- Adversary profiling
- MITRE ATT&CK mapping
- Threat analysis and synthesis
- Intelligence reporting and risk communication

### 06 — Threat Analysis (CISA)

Evaluates a publicly available cybersecurity advisory or vulnerability disclosure, including relevant CISA publications. Examines technical details, potential organizational exposure, security implications, and recommended mitigation measures.

**Skills Demonstrated:**
- Vulnerability and threat analysis
- CISA advisory interpretation
- Technical risk assessment
- Defensive mitigation recommendations
- Security research and documentation

### 07 — Detection & Response Use Case

Documents a scenario-based SOC detection and response investigation involving multiple security signals. Focuses on developing detection logic, correlating relevant activity, validating suspicious behavior, and establishing appropriate analyst triage and response procedures.

**Skills Demonstrated:**
- Detection engineering concepts
- SIEM query development
- Alert correlation
- Security event investigation
- Incident response workflows
- MITRE ATT&CK alignment

### 08 — Multi-Stage Attack Detection

Simulates a multi-stage attack scenario within a controlled environment consisting of three Windows Server virtual machines: an attacker system, a victim system, and a dedicated security system hosting the Elastic dashboard.

The exercise examines authentication failures, credential attack activity, successful access, and subsequent PowerShell execution. Elastic telemetry is used to investigate observed activity, evaluate detection opportunities, and reconstruct relevant portions of the attack sequence.

**Skills Demonstrated:**
- Elastic Security and SIEM investigation
- Windows authentication event analysis
- Endpoint telemetry investigation
- PowerShell execution analysis
- KQL and EQL detection logic
- Event correlation and timeline reconstruction
- MITRE ATT&CK technique mapping

### 09 — Phishing Risk Assessment

Analyzes a simulated 500-user phishing campaign dataset to evaluate user interaction patterns and identify potential departmental phishing-risk concentrations.

Uses spreadsheet-based data analysis, formulas, aggregation, and dashboard visualizations to assess email opens, link clicks, simulated credential submissions, and phishing-reporting behavior. Translates the findings into executive-level observations and security-awareness recommendations.

**Skills Demonstrated:**
- Human-risk and phishing-risk assessment
- Excel data analysis and aggregation
- COUNTIFS-based metric development
- Security dashboard development
- Department-level risk comparisons
- Executive reporting and security recommendations

---

## Tools & Technologies

The projects incorporate a range of security tools, operating systems, and analytical technologies.

| Category | Technologies |
|---|---|
| SIEM & Security Analytics | Elastic Security, Kibana, Elastic Agent |
| Endpoint Telemetry | Windows Sysmon, Windows Event Logging |
| Operating Systems | Windows Server, Windows environments, Kali Linux, Ubuntu |
| Log Analysis | Windows Event Logs, Linux Authentication Logs, Syslog |
| Detection Languages | KQL, EQL |
| Data Analysis | Microsoft Excel, Google Sheets, Python |
| Investigation | Process analysis, authentication analysis, event correlation |
| Frameworks & Intelligence | MITRE ATT&CK, CISA advisories, threat intelligence sources |

*Individual projects use different subsets of these technologies depending on their objectives and lab environments.*

---

## Documentation & Investigation Methodology

Projects follow a structured documentation approach intended to make technical work understandable, reproducible, and reviewable.

Where applicable, project documentation includes:

- **Objectives & Scope:** Defines the purpose, investigative objectives, and boundaries of each exercise.
- **Environment & Architecture:** Describes the lab infrastructure, systems, tools, and relevant configurations.
- **Methodology:** Documents attack simulations, investigative procedures, and technical execution.
- **Detection & Analysis:** Examines available telemetry, detection logic, event relationships, and investigative findings.
- **Evidence & Validation:** Uses supporting artifacts, screenshots, logs, and query results to substantiate conclusions.
- **Findings & Recommendations:** Identifies observed security activity, investigative limitations, and appropriate defensive improvements.
- **Reporting:** Communicates technical findings through structured investigation reports, executive summaries, and response documentation.

The level of technical detail varies by project to reflect its specific objectives and available evidence.

---

## Frameworks & Security Concepts

The portfolio incorporates security concepts and methodologies associated with:

- **MITRE ATT&CK:** Adversary tactics and techniques used to categorize observed or simulated behavior.
- **Security Operations:** Alert triage, event investigation, escalation, and incident documentation.
- **Detection Engineering:** Detection logic development, query analysis, event correlation, and validation.
- **Incident Response:** Investigation, containment considerations, remediation recommendations, and response planning.
- **Threat Intelligence:** Adversary research, vulnerability analysis, and intelligence-driven defensive priorities.
- **Security Risk Assessment:** Data-driven analysis, organizational risk identification, and security-awareness recommendations.

---

## Intended Audience

This portfolio is intended for:

- **SOC Analysts and Security Operations Teams** interested in practical alert investigation, log analysis, and incident response workflows.
- **Security Engineers and Detection Engineers** interested in SIEM technologies, detection logic, endpoint telemetry, and security monitoring.
- **Threat Intelligence and Cybersecurity Analysts** interested in adversary research, vulnerability analysis, and defensive intelligence.
- **Hiring Managers and Technical Recruiters** evaluating hands-on cybersecurity projects, analytical capabilities, and technical documentation.

---

## Disclaimer

All attack simulations, investigations, and security exercises in this repository were conducted in sandboxed, virtualized, or otherwise controlled environments for educational and portfolio-development purposes.

Simulated attack activity does not represent confirmed compromise of production systems or live corporate infrastructure. Findings and conclusions are limited to the telemetry, evidence, and observations documented within each individual project.

No unauthorized access to production systems or live corporate assets was performed as part of these exercises.

---

## Author

**Danny Bermudez**  
Cybersecurity Professional | U.S. Navy Veteran

Focused on security operations, threat detection, incident response, detection engineering, threat intelligence, and application security.

This portfolio reflects an ongoing commitment to developing practical cybersecurity skills through hands-on experimentation, structured investigation, technical research, and continuous learning.

---

## Contributions & Feedback

Feedback, technical suggestions, and constructive recommendations are welcome.

If you identify an opportunity to improve a detection approach, investigative methodology, technical explanation, or defensive recommendation, feel free to open a GitHub Issue or submit a Pull Request.
