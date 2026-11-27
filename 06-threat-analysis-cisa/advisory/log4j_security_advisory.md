# Sample Security Advisory — Apache Log4j / Log4Shell

**Classification:** Internal security communication template  
**Audience:** Application owners, platform engineering, and vulnerability management  
**Subject:** Assess and remediate potential exposure to CVE-2021-44228

## Summary
CVE-2021-44228 (Log4Shell) is a critical remote-code-execution vulnerability involving JNDI lookup functionality in Apache Log4j 2. The affected component is `log4j-core`; applicability depends on the exact Log4j release, Java runtime, configuration, and product packaging. NVD assigns CVSS 3.1 **10.0 (Critical)**. The vulnerability is listed in CISA's Known Exploited Vulnerabilities (KEV) catalog.

This advisory is a sample template based on public information. It does not assert that a particular organization, application, or staging environment is vulnerable.

## Required actions
1. **Identify exposure.** Inventory applications, services, containers, appliances, and vendor products that may bundle Log4j. Determine whether `log4j-core` is present, including in nested or shaded dependencies.
2. **Establish applicability.** Record the exact component version, Java runtime, product/vendor, configuration, internet exposure, and business owner. Do not infer exposure solely from an application name or a scanner result.
3. **Prioritize remediation.** Upgrade to a currently supported release recommended by Apache or the affected product vendor. The initial CVE-specific fixes (2.15.0 for Java 8+, 2.12.2 for Java 7, and 2.3.1 for Java 6) are historical minimum fixes for CVE-2021-44228, not suitable blanket recommendations today; related Log4j vulnerabilities required subsequent releases.
4. **Use compensating controls only when necessary.** If immediate patching is not possible, follow current CISA and vendor mitigation guidance, document the exception and owner, and define a deadline for permanent remediation. Assess operational impact before changing libraries or disabling functionality.
5. **Verify remediation.** Re-scan or otherwise inspect the deployed artifact and dependency inventory, confirm the running version, retain evidence of the change, and monitor for suspicious activity.
6. **Assess possible compromise.** If exposure or suspicious activity is identified, preserve relevant logs and artifacts, follow the organization's incident-response process, and investigate for exploitation and post-exploitation activity. A vulnerable version alone does not prove successful exploitation.

## Detection and investigation considerations
Correlate application and web-server logs, outbound DNS and network connections, endpoint telemetry, process creation, and cloud or identity events where available. Look for suspicious JNDI-related input and unexpected outbound connections, but treat individual strings or alerts as leads requiring validation. Investigate possible follow-on activity such as unexpected child processes, persistence, credential access, or lateral movement only when supported by telemetry.

## Closure criteria
- Affected assets and owners are identified.
- Remediation or approved compensating controls are documented.
- The deployed state is independently verified.
- Any suspected compromise has been triaged through incident response.
- Exceptions, residual risk, and follow-up actions have an owner and due date.

## References
See [`../references/sources.md`](../references/sources.md) for primary-source references and the date reviewed.
