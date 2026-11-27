# Sources and References

The following primary sources support the vulnerability facts, exploitation context, and ATT&CK mappings in this folder. Accessed November 27, 2026.

## Apache Log4j

- Apache Logging Services. (n.d.). *Security vulnerabilities*. https://logging.apache.org/security.html
  - Vendor-maintained vulnerability details, affected component/version ranges, severity, and remediation guidance.
- Apache Software Foundation. (2021, December 14). *Apache Log4j CVEs*. https://news.apache.org/foundation/entry/apache-log4j-cves
  - Initial disclosure context and explanation of CVE-2021-44228 and related Log4j issues.

## CISA and Government Advisories

- Cybersecurity and Infrastructure Security Agency, Federal Bureau of Investigation, National Security Agency, Australian Cyber Security Centre, Canadian Centre for Cyber Security, CERT NZ, New Zealand NCSC, and NCSC-UK. (2021, December). *Mitigating Log4Shell and other Log4j-related vulnerabilities* (AA21-356A). https://www.cisa.gov/sites/default/files/publications/AA21-356A_Joint_CSA_Mitigating_Log4Shell_and_Other_Log4j-Related_Vulnerabilities.pdf
  - Joint guidance on identifying vulnerable assets, patching, temporary mitigations, verification, and threat hunting.
- Cybersecurity and Infrastructure Security Agency, Federal Bureau of Investigation, National Security Agency, Australian Cyber Security Centre, Canadian Centre for Cyber Security, CERT NZ, New Zealand NCSC, and NCSC-UK. (2022). *2021 top routinely exploited vulnerabilities* (AA22-117A). https://www.cisa.gov/sites/default/files/publications/AA22-117A_Joint_CSA_2021_Top_Routinely_Exploited_Vulnerabilities_Final.pdf
  - Government reporting that identifies CVE-2021-44228 among the top routinely exploited vulnerabilities in 2021.

## MITRE ATT&CK

- MITRE. (n.d.). *Phishing: Spearphishing Link (T1566.002)*. https://attack.mitre.org/techniques/T1566/002/
- MITRE. (n.d.). *Input Capture: Web Portal Capture (T1056.003)*. https://attack.mitre.org/techniques/T1056/003/
- MITRE. (n.d.). *Valid Accounts (T1078)*. https://attack.mitre.org/techniques/T1078/
- MITRE. (n.d.). *Exploit Public-Facing Application (T1190)*. https://attack.mitre.org/techniques/T1190/
- MITRE. (n.d.). *Command and Scripting Interpreter (T1059)*. https://attack.mitre.org/techniques/T1059/

## Research Notes

- ATT&CK mappings in this repository are analytical associations, not proof that a technique occurred in a particular incident.
- The credential-harvesting analysis is scenario-based because no original email, URL, web page, or authentication telemetry was included in the supplied archive.
- The Log4Shell analysis is public-source research and does not establish exposure or compromise of a specific environment.
