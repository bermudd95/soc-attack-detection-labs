# 09 — Enterprise Phishing Simulation & Human Risk Assessment

## Project overview

This portfolio project analyzes a simulated phishing-campaign dataset containing 500 user records across five departments: Finance, Sales, Operations, HR, and IT. It evaluates four recorded behaviors: email opens, link clicks, credential submissions, and phishing reports.

The analysis uses an Excel dashboard and supporting Markdown reports to summarize organization-wide results, compare departments, identify where observed interactions were concentrated, and recommend proportionate security-awareness and identity-protection actions.

> **Scope:** The workbook contains a simulated dataset. Credential-submission events represent responses within the simulation; they are not evidence that real credentials were exposed, that accounts were compromised, or that an actual phishing incident occurred.

## Project structure

- [`executive-report.md`](executive-report.md) — executive findings, interpretation, limitations, and prioritized recommendations.
- [`dataset-metrics.md`](dataset-metrics.md) — metric definitions, verified calculations, departmental comparison, and data-quality checks.
- `phishing-simulation-human-risk-assessment.xlsx` — Excel workbook containing the dashboard, formulas, charts, and 500-row source dataset.

## Key findings

- 500 simulated users across five departments (100 per department).
- 367 users opened the simulated email (73.4%).
- 25 users clicked the link (5.0% of the cohort).
- 25 users submitted credentials in the simulation (5.0% of the cohort).
- 192 users reported the email (38.4% of the cohort).
- All 25 recorded clicks and all 25 recorded credential submissions were in Finance. This is a concentration in the observed simulation outcomes, not proof that all organizational phishing risk resides in Finance.
- IT had the highest department-level reporting rate (67.0%).

## How to review

1. Read the executive report for the business interpretation and recommended actions.
2. Review the metric definitions and department-level calculations in `dataset-metrics.md`.
3. Open the Excel workbook to inspect the raw records, formula-driven dashboard, and charts.

## Analytical limitations

The source dataset does not include event timestamps, message content, delivery metadata, user roles, repeat-campaign history, or details about the simulated credential form. It therefore cannot establish reporting speed, email-delivery rates, actual credential compromise, account takeover, control effectiveness, or causal explanations for department differences. The Q2 2026 label is retained from the original dashboard and is not independently verifiable from row-level timestamps because none are present.
