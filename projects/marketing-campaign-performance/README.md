# Marketing campaign performance

**Decision:** Where should the next $10,000 of acquisition budget go?

[Download interactive dashboard](dashboard.html) · [Data](data.csv) · [SQL](analysis.sql) · [Power BI DAX](powerbi-measures.dax) · [Tableau and Power BI build guide](BI-BUILD.md)

## Data and design
192 synthetic campaign-week records. Created solely for this practice exercise; no real employer, patient, or customer records. One row per campaign-week. Main dimension: channel. The following results are calculated directly from the included CSV.

| channel | Revenue | ROAS | Rows |
|---|---:|---:|---:|
| Paid search | 54,482 | 1.42x | 48 |
| Paid social | 36,847 | 0.88x | 48 |
| Email | 164,096 | 3.41x | 48 |
| Display | 67,424 | 1.36x | 48 |

**Finding:** Email has the highest revenue (164,096); Email has the highest roas (3.41x). Prioritize a diagnostic review rather than treating these simulated relationships as causal evidence.

**Interpretation:** ROAS means attributed revenue per advertising dollar; it is not profit or incremental revenue. Compare CAC and volume alongside ROAS. A controlled incrementality test is needed before reallocating budget.

## Reproduce
Run `python verify.py` from this folder to load the CSV in SQLite, run the included queries and check results against the dashboard summary. Open dashboard.html locally for the interactive preview. The native BI build instructions and measures support recreation; the HTML is not a Tableau or Power BI export.

AI-assisted practice case; review and reproduce the analysis before presenting it in an interview.
