# Simulation Data Architecture & Verified Metrics

## Dataset scope

The workbook contains 500 user-level records across five departments. Each department contains 100 records. The recorded Boolean fields are:

- `Email_Opened`
- `Link_Clicked`
- `Credentials_Submitted`
- `Reported_Email`

The calculations below were checked against the 500 rows in `phishing-simulation-human-risk-assessment.xlsx`.

## Global performance metrics

| Metric | Count | Rate | Denominator |
|---|---:|---:|---:|
| Email opened | 367 | 73.4% | 500 users |
| Link clicked | 25 | 5.0% | 500 users |
| Credentials submitted | 25 | 5.0% | 500 users |
| Email reported | 192 | 38.4% | 500 users |

Additional conversion observations:

- 25 of 367 users who opened the email clicked the link (6.8% of openers).
- 25 of 25 users who clicked also submitted credentials (100% of recorded clickers).
- No recorded click occurred without an email-open event.
- No recorded credential submission occurred without a link-click event.

These are descriptive results from this dataset. They should not be generalized to a real organization or compared with an industry benchmark without a defined, comparable methodology.

## Department-level comparison

All rates below use the department's 100-person cohort as the denominator.

| Department | Users | Opened | Open rate | Clicked | Click rate | Submitted | Submission rate | Reported | Reporting rate |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Finance | 100 | 75 | 75.0% | 25 | 25.0% | 25 | 25.0% | 25 | 25.0% |
| Sales | 100 | 75 | 75.0% | 0 | 0.0% | 0 | 0.0% | 33 | 33.0% |
| Operations | 100 | 75 | 75.0% | 0 | 0.0% | 0 | 0.0% | 33 | 33.0% |
| HR | 100 | 75 | 75.0% | 0 | 0.0% | 0 | 0.0% | 34 | 34.0% |
| IT | 100 | 67 | 67.0% | 0 | 0.0% | 0 | 0.0% | 67 | 67.0% |
| **Total** | **500** | **367** | **73.4%** | **25** | **5.0%** | **25** | **5.0%** | **192** | **38.4%** |

## Interpretation

- Finance accounts for all 25 observed clicks and all 25 simulated credential submissions. Within Finance, 25% clicked and 25% submitted credentials.
- The data does not establish that 100% of the organization's overall phishing risk is in Finance. It establishes only that all recorded click and credential-submission events in this particular simulation occurred in that department.
- IT has the highest observed reporting rate (67.0%) and no recorded clicks or credential submissions in this dataset. This single simulation does not prove that IT has eliminated phishing risk or that its behavior will persist across campaigns.
- Reporting and clicking are separate recorded outcomes. The dataset contains no timestamps, so reporting speed or reporting velocity cannot be calculated.

## Data-quality checks

The following consistency checks passed for the supplied records:

1. Each department contains 100 user records.
2. Every recorded click is associated with an email-open event.
3. Every recorded credential submission is associated with a link click.
4. All 25 click records and all 25 credential-submission records are in Finance.

## Metric definitions and limitations

- **Open rate:** users with `Email_Opened = TRUE` divided by all 500 users. This is not a message-delivery rate; the workbook does not include delivery or bounce status.
- **Click rate:** users with `Link_Clicked = TRUE` divided by all 500 users. The opener-to-click conversion is separately calculated using 367 openers as the denominator.
- **Credential submission rate:** users with `Credentials_Submitted = TRUE` divided by all 500 users. This represents simulated form submissions, not confirmed disclosure of real credentials.
- **Reporting rate:** users with `Reported_Email = TRUE` divided by all 500 users. Without timestamps, it measures the proportion reporting, not how quickly they reported.

The dataset has no event timestamps, message content, user-role details, campaign-delivery records, repeated-campaign observations, or evidence of actual credential use. It cannot support conclusions about response time, account compromise, financial loss, control effectiveness, causation, or longitudinal improvement. The Q2 2026 period label comes from the original dashboard and is not independently confirmed by timestamped source records.
