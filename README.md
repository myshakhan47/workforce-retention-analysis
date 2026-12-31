[![Mysha Fahmida Khan · Business Analyst Portfolio](assets/portfolio-banner.svg)](PORTFOLIO.md)

**[Start with the recruiter-friendly portfolio →](PORTFOLIO.md)**

[Process mining](projects/order-to-cash-process-mining/) · [Requirements & UAT](projects/requirements-uat-traceability/) · [NYC 311](https://github.com/myshakhan47/nyc-311-heating-dashboard) · [LinkedIn](https://www.linkedin.com/in/khanmysha/)

---

# Workforce Retention Analysis | SQL

**Where should HR start?** Customer Support had the highest departure share. Operations lost the most people. The choice depends on whether the objective is to investigate relative risk or plan replacement capacity.

[Compare the SQL results](department_results.csv) · [Read the decision brief](BUSINESS-BRIEF.md) · [Explore my NYC 311 research](https://github.com/myshakhan47/nyc-311-heating-dashboard/tree/main/research)

![Chart: Customer Support has the highest fictional observed departure share at 25.0%.](results-preview.png)

**Business question:** Which departments should an HR business partner investigate first for potential retention issues?

## Method

This case study uses a **fictional 320-person opening cohort** for one hypothetical quarter. Opening department is the grouping field; the outcome is whether each person left during the quarter. The denominator is the number of opening-cohort employees with known outcomes in each department. New hires after the quarter opened are outside the scope. This is an opening-cohort departure share, not a company turnover rate based on average headcount.

The query excludes four records without an opening department, then nine more without a known outcome. It also suppresses the People department, which has just 15 known outcomes, below the demo cutoff of 20. The four displayed departments cover 292 known outcomes. Twenty is an illustrative threshold, not a rule for real HR reporting.

## Findings in the fictional data

| Opening department | Known outcomes | Departures | Departure share |
|---|---:|---:|---:|
| Customer Support | 76 | 19 | 25.0% |
| Operations | 93 | 22 | 23.7% |
| Sales | 70 | 11 | 15.7% |
| Finance | 53 | 7 | 13.2% |

**Recommendation:** Look first at Customer Support for the highest observed share and Operations for the highest number of departures. In a real analysis, compare several quarters and check tenure, voluntary versus involuntary departures, and department transfers before recommending any staffing or retention change. One fictional quarter cannot explain why people left.

## Run it and learn it

- Start with [the 12-row walkthrough](BEGINNER.md) to learn what `WHERE`, `GROUP BY`, and `HAVING` each do.
- See the larger [analysis query](case_study.sql) and [generated report](department_results.csv).
- Run `python build_case_study.py` using Python 3. It recreates both CSVs, runs the query in SQLite, and checks row counts, group suppression, and expected results. No additional packages are required.

This project is a separate practice case. It does not use employee records or claim results from an academic model.

## More business analytics cases

- [Marketing campaign performance](projects/marketing-campaign-performance/) — Where should the next $10,000 of acquisition budget go?
- [Accounts payable control tower](projects/accounts-payable-control/) — Which supplier or invoice issue is driving overdue exposure?
- [Service operations capacity](projects/service-operations-capacity/) — Which service region needs scheduling or capacity investigation?
