# Order-to-Cash Process Intelligence | Expanded v2

**Business question:** How do elapsed cycle time and workflow exceptions vary by order cohort, sales channel and priority, and what should the operations team investigate first?

![Expanded dashboard overview](overview.svg)

[Open/download the interactive dashboard](dashboard.html) (save the HTML and open locally). [See the original smaller case](../README.md).

This is a synthetic, AI-assisted simulation with **480 orders and 3,180 event rows**. No production system, customer information, employer or client data, or live Celonis environment was used. v2 is a separate simulation; v1 vs v2 is not a measured process improvement.

**New decision analysis:** [Beyond late orders — frequency versus severity](sla-priority/) compares which workflow has the highest number of late orders and which has the most descriptive time beyond target, with source data, SQL and a verified figure.

## Executive overview

| KPI | Result | Denominator |
|---|---:|---|
| Completed orders | 456 (95%) | 480 all orders |
| Open / cancelled | 12 / 12 | 480 all orders |
| Mean / median cycle | 48.42 h / 44 h | 456 completed |
| Above hypothetical 48h target | 189 (41.45%) | 456 completed |
| Credit hold | 107 (23.46%) | 456 completed |
| Invoice correction | 114 (25.00%) | 456 completed |

The longest average completed-case transition is **credit hold → approval (26.47 h over 107 occurrences)**. In total, invoice → payment has more elapsed hours (7,706 over 456 occurrences), but those hours could include standard payment terms.

**Channel:** Partner completion averages 53.31 h vs Direct 44.27 h. Partner breached the target on 70/144 completed orders (48.6%), and Direct 55/168 (32.7%). **Cohorts:** May has the largest mean (53.64 h, 76 completed), with 43/76 breaching the target. January's mean is 44.05 h, 23/76 breaches. Differences are designed variation in synthetic input and must not be interpreted as actual service deterioration.

## Recommended analyst approach

| Exception | Possible control to pilot | Success metrics / guardrails |
|---|---|---|
| Credit holds | Assign queue owner, document reasons, define escalation and review cadence | Hold→approval elapsed time; track incorrect approvals as guardrail |
| Invoice correction | Reconcile order, shipment and invoice before dispatch; collect reason codes | Correction rate among invoiced orders and late payments |
| Open work | Add a separate as-of-age queue report | Count and age open orders; do not quietly remove them from operations reporting |
| Channel difference | Compare mix of priority, hold and rework before proposing staffing changes | Stable cohort and completed denominator; monitor channel-specific volume |

No cost savings or causal impacts are estimated. Priorities and channels were not randomly assigned. Completed-cycle metrics exclude cancelled and unfinished orders (potential selection bias); the dashboard explicitly displays all dispositions. No open-age KPI is shown because observation cutoff and age at cutoff were not simulated. An event-to-event duration is elapsed time, not active labor.

## Reproducible files

- [data/](data/) — six monthly events CSVs, one per order-received cohort. Event sequence is the order within an order ID. Events may cross month boundaries; UTC. Terminal payment means completed, cancellation means cancelled, no terminal event means open.
- [case_summary.csv](case_summary.csv) — one row per case, blank duration for non-completed orders; hold/rework flags are observed to date.
- [segment_summary.csv](segment_summary.csv) — computed monthly, channel and priority comparisons.
- [transition_summary.csv](transition_summary.csv) — completed-case transition waits.
- [analysis.sql](analysis.sql) — case aggregation, window functions and grouped metrics.
- [validate.py](validate.py) — standard-library Python and SQLite validation, including all segment/transition rows and main KPIs. Run `python3 validate.py`.
- [dashboard.html](dashboard.html) — offline dashboard with cohort/channel/priority filters, disposition mix, monthly mean, channel target breaches, priority comparison, path frequency and transition waits.

### Beginner interview explanation

“Each order has a unique case ID. Each step has a timestamp. I group the steps by order, calculate how much time passes from receipt to payment on completed cases, and compare paths. In this simulated dataset I found that credit approval had the longest mean step-to-step wait, while 189 of 456 completed orders exceeded an illustrative 48-hour target. I would confirm causes with stakeholders, pilot an escalation rule and test the change before recommending rollout. Open orders are displayed separately so the metrics don’t hide unfinished work.”

**Skills shown:** process mapping, event log design, SQL grouping and window functions, cohort KPIs, requirements, exception handling, stakeholder recommendations and quality checks. Separate from actual Celonis coursework or certification.
