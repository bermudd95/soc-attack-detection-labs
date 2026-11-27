# References and Research Sources

Sources reviewed: 2026-11-27. Always consult the current vendor/product advisory before making remediation decisions.

1. Cybersecurity and Infrastructure Security Agency (CISA). (2021, December 22). *Mitigating Log4Shell and other Log4j-related vulnerabilities* (AA21-356A). https://www.cisa.gov/news-events/cybersecurity-advisories/aa21-356a
2. National Institute of Standards and Technology. *CVE-2021-44228 detail*. National Vulnerability Database. https://nvd.nist.gov/vuln/detail/CVE-2021-44228
3. Apache Software Foundation. *Apache Log4j security vulnerabilities*. https://logging.apache.org/security.html
4. Apache Software Foundation. *Apache Log4j 2 download and maintenance information*. https://logging.apache.org/log4j/2.x/download.cgi

## Interpretation notes
- NVD identifies CVE-2021-44228 as CVSS 3.1 10.0 (Critical) and lists it in CISA KEV.
- Apache's security page documents the affected and fixed version ranges for Log4j vulnerabilities. The initial CVE-2021-44228 fixes were followed by additional security fixes; use a currently supported release rather than treating the first fix as a current baseline.
- CISA's joint advisory provides organizational mitigation, inventory, verification, threat-hunting, and incident-response guidance.
