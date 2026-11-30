# Executive Human Risk Assessment & Mitigation Strategy

**Document reference:** SEC-2026-Q2-PHISH01  
**Prepared by:** Cybersecurity Analyst Team  
**Assessment basis:** Simulated phishing dataset; 500 user records across five departments

## 1. Executive summary

The supplied dataset records the outcomes of a simulated phishing campaign involving 500 users across Finance, Sales, Operations, HR, and IT. In aggregate, 367 users opened the simulated email (73.4%), 25 clicked the link (5.0%), 25 submitted credentials in the simulation (5.0%), and 192 reported the email (38.4%).

The most significant observed concentration is in Finance: all 25 recorded clicks and all 25 simulated credential submissions occurred in this department. Finance's department-level click and submission rates were each 25.0%. This is a material finding for prioritizing follow-up, but it does not mean that all organizational phishing risk is confined to Finance. IT recorded the highest reporting rate at 67.0%, with no clicks or simulated credential submissions in this dataset.

These results are simulation outcomes, not evidence of real credential exposure, account compromise, or a live incident. The source data contains no timestamps, so reporting speed cannot be assessed.

## 2. Findings

### Finance — priority for targeted follow-up

Finance had 25 clicks and 25 simulated credential submissions among 100 users. Its reporting rate was 25.0%. The concentration warrants a focused review of the simulated lure, user experience, training coverage, and relevant identity safeguards. The data alone does not explain why this department's outcomes differed or prove that any specific control failed.

### IT — highest observed reporting rate

IT recorded a 67.0% reporting rate and no clicks or simulated credential submissions. This is the strongest reporting result in this dataset. It should be treated as a useful practice to investigate and potentially share, not proof that the department has a flawless or permanently effective security culture.

### Other departments

Sales and Operations each had a 33.0% reporting rate; HR had a 34.0% reporting rate. None recorded clicks or simulated credential submissions in the supplied dataset. These outcomes are limited to this campaign and do not establish future behavior.

## 3. Recommended actions

1. **Validate the campaign and its measurement.** Confirm the simulation design, denominator definitions, tracking coverage, and whether the credential-submission event was generated only by the training platform. Preserve the distinction between simulated submission and real credential exposure.
2. **Prioritize Finance-focused awareness follow-up.** Review the lure and workflow used in the exercise, then deliver role-relevant training on invoice fraud, payment-change requests, sender verification, and reporting procedures. Use a follow-up simulation to assess whether outcomes improve.
3. **Review identity safeguards as a preventive measure.** Independently verify MFA coverage, phishing-resistant authentication opportunities, conditional-access policies, and credential/session response procedures for relevant Finance systems. The simulation data does not establish that these controls are absent or failed.
4. **Reinforce reporting across all departments.** Examine the reporting path for ease of use, provide clear instructions, and consider learning from the practices associated with IT's higher reporting proportion. Avoid treating reporting rate as reporting speed.
5. **Establish repeatable measurement.** Add event timestamps, delivery/bounce status, message/lure metadata, and campaign identifiers to future exercises. Compare departments and campaigns using consistent definitions and denominators.

## 4. Measurement plan

For the next exercise, track at minimum: delivered messages, opens, unique clicks, simulated credential submissions, reports, and timestamps for each event. Report both cohort-level rates and stage-to-stage conversion rates (for example, clicks among openers). Use repeated campaigns to evaluate trends rather than drawing conclusions from a single exercise.

## 5. Limitations

The dataset contains 500 user-level records and four Boolean behavior fields. It does not include timestamps, message content, delivery status, user roles, actual authentication logs, or evidence of real credential use. Therefore, this assessment cannot establish reporting latency, actual compromise, financial impact, causal factors, or the effectiveness of deployed technical controls. The Q2 2026 label is retained from the original dashboard but cannot be validated from timestamped records because no timestamps are supplied.

## Conclusion

The clearest actionable finding is the concentration of simulated clicks and credential submissions in Finance. A proportionate response is to validate the exercise, conduct focused awareness follow-up, review relevant identity protections, and improve telemetry in the next campaign. The results should be presented as a baseline from one simulated exercise—not as proof of a live breach or a complete measure of enterprise-wide phishing risk.
