# Workforce Retention Analysis

**Business question:** Which departments show the highest share of departures among employees with known outcomes in this sample? Which groups are too small to report?

This is a small, reproducible **SQL demo using 12 fictional employee records**. It does not reproduce any coursework model or report results from a real employer.

## Results

| Department | Known outcomes | Departures | Departure share |
|---|---:|---:|---:|
| Operations | 4 | 2 | 50.0% |
| Sales | 3 | 1 | 33.3% |

Of the 12 records, two lack a department and one lacks a known outcome. Nine records remain before grouping. HR has two known outcomes, below the demo's reporting threshold of three, so seven records contribute to the displayed rates.

**Business takeaway:** Operations has the higher observed share in this demo, but the samples are too small for a staffing decision. A real follow-up would use multiple reporting periods, consistent headcount and departure definitions, and a meaningful minimum group size. These snapshot shares are not annual turnover rates and do not explain why anyone left.

## Run it

Run these files in order in SQLite, or from a terminal with the SQLite CLI installed:

```sh
cat beginner_sample_data.sql beginner_analysis.sql | sqlite3 -header -column :memory:
```

Use a fresh database if running the script again. The query filters incomplete rows with `WHERE`, groups the remaining rows by department with `GROUP BY`, and filters small groups with `HAVING`. A `NULL` outcome means unknown, not retained.
