# Service operations capacity

**Decision:** Which service region needs scheduling or capacity investigation?

[Download interactive dashboard](dashboard.html) · [Data](data.csv) · [SQL](analysis.sql) · [Power BI DAX](powerbi-measures.dax) · [Tableau and Power BI build guide](BI-BUILD.md)

## Data and design
192 synthetic region-week records. Created solely for this practice exercise; no real employer, patient, or customer records. One row per region-week. Main dimension: region. The following results are calculated directly from the included CSV.

| region | Undelivered hours | Delivery rate | Rows |
|---|---:|---:|---:|
| North | 1,132 | 88.8% | 48 |
| East | 2,014 | 79.6% | 48 |
| South | 1,113 | 88.9% | 48 |
| West | 1,022 | 89.5% | 48 |

**Finding:** East has the highest undelivered hours (2,014); West has the highest delivery rate (89.5%). Prioritize a diagnostic review rather than treating these simulated relationships as causal evidence.

**Interpretation:** All records represent invented weekly aggregates, not patient, worker or employer records. Undelivered hours are a capacity signal, not a clinical outcome. Check demand, travel and cancellations before changing staffing.

## Reproduce
Run `python verify.py` from this folder to load the CSV in SQLite, run the included queries and check results against the dashboard summary. Open dashboard.html locally for the interactive preview. The native BI build instructions and measures support recreation; the HTML is not a Tableau or Power BI export.

AI-assisted practice case; review and reproduce the analysis before presenting it in an interview.
