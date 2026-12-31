# Decision brief | Workforce Retention

**Stakeholder:** HR business partner and department managers  
**Scenario:** One hypothetical quarter, with one week available to investigate employee departures.  
**Decision required:** Decide where to investigate first and what evidence to collect before proposing a retention intervention.

## Executive recommendation

Start the diagnostic review with Customer Support and Operations, for different reasons.

| Objective | Priority | Evidence |
|---|---|---|
| Understand the highest observed departure share | Customer Support | 19 of 76 known outcomes = 25.0% |
| Understand the largest observed departure count | Operations | 22 of 93 known outcomes = 23.7% |

Customer Support's share is approximately 1.3 percentage points higher; Operations has three more departures. Neither measure alone establishes which department has a more serious underlying retention problem. The choice depends on the stakeholder's definition of success.

## Approach and controls

One source row represents one person in the 320-person opening cohort. The outcome is 1 for departure, 0 for no departure, and blank for unknown. The numerator counts departures during the hypothetical quarter; the denominator counts known outcomes in the opening department. New hires are out of scope.

| Reconciliation step | Records remaining |
|---|---:|
| Opening cohort | 320 |
| Remove 4 missing opening departments | 316 |
| Remove 9 additional unknown outcomes | 307 |
| Suppress People (15 known outcomes) under the 20-person demo threshold | 292 |

The employee ID is unique and the schema constrains known outcomes to 0 or 1. Small groups are suppressed from the displayed comparison, not treated as zero departures. At a threshold of 10, People appears (3/15 = 20.0%); the same four departments appear at thresholds of 20 and 30. The threshold is illustrative, not a real privacy or statistical policy.

## Proposed follow-up — not implemented

| Step | Proposed owner | Evidence or decision |
|---|---|---|
| Reconcile the cohort and missing data | HR reporting | Validate opening headcount, outcome completeness and department transfers. |
| Investigate the two priority departments | HR partner and department managers | Examine tenure, voluntary versus involuntary departures and multiple quarters; confirm whether missing outcomes may bias the result. |
| Define a response only after reviewing evidence | HR partner | If a plausible, actionable cause emerges, agree on a limited pilot and consistent success measures. Monitor cohort departure share and absolute departure count over comparable periods. |

Use access controls for any real employee-level data and publish aggregates only after privacy review. The fictional exercise does not justify decisions about individuals, prove causes, or demonstrate a measured reduction in departures.

## Evidence pack

- [Department comparison](department_results.csv) and [visual preview](results-preview.png)
- [Source cohort](fictional_cohort.csv) and [SQL logic](case_study.sql)
- [Rebuild data and results](build_case_study.py) and [check threshold sensitivity](qa_sensitivity.py)

## Interview walkthrough

This is an AI-assisted independent practice case, not an employer project. After reproducing it, explain the logic in your own words:

> The goal was to help HR choose where to investigate departures. The SQL filters missing information and compares departure shares and counts by department. Customer Support has the highest share, but Operations has the largest count. I would clarify the stakeholder's objective, check the quality of the underlying data and ask for several quarters of evidence before proposing a change.

Be ready to explain why unknown outcomes are excluded, why small groups are suppressed and why a count can lead to a different recommendation from a rate. [Practice the SQL basics](BEGINNER.md).

[Back to the project README](README.md) · [Full portfolio](PORTFOLIO.md)
