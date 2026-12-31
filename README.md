[![Mysha Fahmida Khan · Business Analyst Portfolio](assets/portfolio-banner.svg)](PORTFOLIO.md)

# Workforce Retention Analysis | SQL & Business Decision-Making

**The business question:** If HR has one week to investigate employee departures, where should it start?

The answer depends on the objective. In this fictional cohort, **Customer Support has the highest observed departure share (25.0%)**, while **Operations has the most departures (22)**. A rate highlights relative risk; a count highlights the scale of the staffing problem.

[Read the decision brief](BUSINESS-BRIEF.md) · [View the SQL results](department_results.csv) · [Explore the full Business Analyst portfolio](PORTFOLIO.md)

![Fictional departure shares by opening department](results-preview.png)

## Results at a glance

| Opening department | Known outcomes | Departures | Departure share |
|---|---:|---:|---:|
| Customer Support | 76 | 19 | **25.0%** |
| Operations | 93 | **22** | 23.7% |
| Sales | 70 | 11 | 15.7% |
| Finance | 53 | 7 | 13.2% |

**Business recommendation:** Investigate Customer Support first if the objective is to understand the highest relative departure share. Include Operations when planning coverage or replacement capacity, because it has three more observed departures. Treat both as diagnostic priorities, not proof of a retention problem or a staffing decision.

## How the analysis works

This independent, AI-assisted practice case uses an intentionally fictional **320-person opening cohort** for one hypothetical quarter.

1. **Define the KPI.** Departures during the quarter ÷ opening-cohort employees with known outcomes in each department. This is a cohort departure share, not annual turnover or turnover based on average headcount.
2. **Check data quality.** Exclude 4 rows without an opening department and 9 additional rows with an unknown outcome. A missing outcome is not evidence that someone stayed.
3. **Group and compare.** Use SQL aggregation to calculate counts and shares. The 307 remaining known outcomes include 15 in People; that group is suppressed by the illustrative minimum of 20. The four reported groups contain 292 known outcomes.
4. **Check reporting sensitivity.** At a minimum of 10 known outcomes, People appears with 3/15 departures (20.0%). At 20 or 30, the same four groups appear. Choose the threshold before viewing results.

New hires during the quarter are outside this cohort. The dataset was generated with different department departure patterns, so those patterns are not real-world evidence. No employee records, client outcomes or realized savings are represented.

## Evidence and reproducibility

| Artifact | What it demonstrates |
|---|---|
| [Decision brief](BUSINESS-BRIEF.md) | Stakeholder question, KPI, prioritization, controls and proposed follow-up |
| [Source cohort](fictional_cohort.csv) and [data schema](case_study_schema.sql) | Row-level data and valid outcome definitions |
| [SQL query](case_study.sql) and [results CSV](department_results.csv) | Data filtering, grouping, small-group suppression and calculated KPIs |
| [Python build](build_case_study.py) and [QA sensitivity check](qa_sensitivity.py) | Reproducible data generation and reporting-threshold checks |

Run from the repository root with Python 3 (standard library only; the build regenerates the fictional CSVs):

```sh
python build_case_study.py
python qa_sensitivity.py
```

New to SQL? [Start with the 12-row beginner walkthrough](BEGINNER.md).

## More Business Analyst case studies

| Case | Key decision and evidence |
|---|---|
| [Order-to-cash process mining](projects/order-to-cash-process-mining/v2/) | 480 simulated orders; [frequency vs. severity](projects/order-to-cash-process-mining/v2/sla-priority/) shows why the most late orders and the most excess hours point to different workflows. |
| [Requirements & UAT](projects/requirements-uat-traceability/v2/) | 54 scenarios across two simulated release cycles; a 96.2% executed-test pass rate still leads to a no-go decision. |
| [Accounts payable](projects/accounts-payable-control/) | Identify suppliers with overdue invoice exposure. |
| [Marketing campaigns](projects/marketing-campaign-performance/) | Compare advertising revenue efficiency before reallocating budget. |
| [Service operations](projects/service-operations-capacity/) | Identify regional scheduling and delivery gaps. |

[Full portfolio and dashboard links](PORTFOLIO.md) · [All cases](projects/) · [NYC 311 project (separate repository)](https://github.com/myshakhan47/nyc-311-heating-dashboard)
