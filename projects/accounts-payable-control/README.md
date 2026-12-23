# Accounts payable control tower

**Decision:** Which supplier or invoice issue is driving overdue exposure?

[Download interactive dashboard](dashboard.html) · [Data](data.csv) · [SQL](analysis.sql) · [Power BI DAX](powerbi-measures.dax) · [Tableau and Power BI build guide](BI-BUILD.md)

## Data and design
288 synthetic invoice records. Created solely for this practice exercise; no real employer, patient, or customer records. One row per invoice. Main dimension: supplier. The following results are calculated directly from the included CSV.

| supplier | Open overdue ($) | Overdue invoice rate | Rows |
|---|---:|---:|---:|
| Northstar | 42,114 | 34.6% | 72 |
| Meridian | 99,263 | 55.6% | 72 |
| Harbor | 56,101 | 42.4% | 72 |
| Summit | 57,164 | 51.6% | 72 |

**Finding:** Meridian has the highest open overdue ($) (99,263); Meridian has the highest overdue invoice rate (55.6%). Prioritize a diagnostic review rather than treating these simulated relationships as causal evidence.

**Interpretation:** Negative days_to_due means past due on the fictional reporting snapshot. Unpaid invoices have cycle_days=0 as a placeholder and are excluded from average paid cycle time. Exposure is not loss.

## Reproduce
Run `python verify.py` from this folder to load the CSV in SQLite, run the included queries and check results against the dashboard summary. Open dashboard.html locally for the interactive preview. The native BI build instructions and measures support recreation; the HTML is not a Tableau or Power BI export.

AI-assisted practice case; review and reproduce the analysis before presenting it in an interview.
