![Mysha Fahmida Khan — Business Analyst | BI | Process improvement](assets/portfolio-banner.svg)

# Business Analyst Portfolio

**Mysha Fahmida Khan** · Business Analytics, Montclair State University  
Business analysis · BI reporting · process improvement · requirements and testing

[LinkedIn](https://www.linkedin.com/in/khanmysha/) · [GitHub profile](https://github.com/myshakhan47)

## Featured case studies

Start with these projects to see how business questions translate into evidence, decisions and next steps. The scenarios are independent, AI-assisted practice cases; simulated outcomes are not client results.

### Process improvement | [Order-to-cash process mining](projects/order-to-cash-process-mining/v2/)

**Decision:** Which workflow should operations investigate to improve order completion?

480 simulated orders and 3,180 timestamped events. Of 456 completed orders, 189 (41.4%, rounded to one decimal) took more than the illustrative 48-hour target. Credit-hold approval had the longest average step-to-step wait (26.47 hours).

**New decision insight:** Invoice-correction-only orders account for the most late orders (82), but credit-hold-only orders account for the most time beyond target (1,201 descriptive excess hours). Prioritize the workflow that matches the process owner's objective, then investigate reasons and pilot a control. Excess hours are not labor, cost or recoverable savings.

[Frequency vs. severity analysis](projects/order-to-cash-process-mining/v2/sla-priority/) · [Visual overview](projects/order-to-cash-process-mining/v2/overview.svg) · [Interactive dashboard file](projects/order-to-cash-process-mining/v2/dashboard.html) · [SQL](projects/order-to-cash-process-mining/v2/analysis.sql)

*Skills: process discovery, variants, bottleneck analysis, KPI definitions, SLA-style prioritization and control recommendations. Celonis-inspired concepts implemented with SQL/HTML, not a live Celonis instance.*

### Business analysis | [Requirements & UAT release readiness](projects/requirements-uat-traceability/v2/)

**Decision:** Is a fictional online returns service ready to launch?

18 requirements, 54 test scenarios and 108 execution records across two simulated release cycles. Executed-test pass rate improved from 87.8% to 96.2%, but only 8 of 11 mandatory requirements passed and two unresolved critical/high defects remained in the second cycle. **Recommendation: no-go** until the acceptance criteria are met.

[Visual overview](projects/requirements-uat-traceability/v2/preview.svg) · [Interactive dashboard file](projects/requirements-uat-traceability/v2/dashboard.html) · [Requirements matrix](projects/requirements-uat-traceability/v2/requirements.csv) · [Defect register](projects/requirements-uat-traceability/v2/defect_register.csv)

*Skills: requirements traceability, acceptance criteria, negative and boundary testing, regression testing, defect triage and release judgment.*

### People analytics | [Workforce retention](README.md)

**Decision:** Which departments should HR investigate first?

A 320-person fictional opening cohort. Customer Support has the highest observed departure share (25.0%); Operations has the largest observed departure count (22). Define the metric and stakeholder objective before proposing action, and check missing data and small-group reporting.

[Decision brief](BUSINESS-BRIEF.md) · [Results](department_results.csv) · [SQL](case_study.sql) · [Quality and threshold checks](qa_sensitivity.py)

*Skills: SQL, KPI design, data-quality reconciliation, sensitivity analysis and communicating recommendations.*

### Additional public-data project | [NYC 311 heating requests](https://github.com/myshakhan47/nyc-311-heating-dashboard)

**Decision:** How can service response times be compared when closure records are incomplete?

A separate portfolio project on heating-service requests and data quality. The project distinguishes administrative closure from proof of repair. [Research and reproducible analysis](https://github.com/myshakhan47/nyc-311-heating-dashboard/tree/main/research).

## Additional analytics projects

| Case | Business focus |
|---|---|
| [Retail operating review](business/) | Revenue, contribution, delivery, customer concentration and hiring funnel |
| [Marketing campaigns](projects/marketing-campaign-performance/) | Acquisition efficiency and budget prioritization |
| [Accounts payable](projects/accounts-payable-control/) | Invoice and supplier overdue exposure |
| [Service capacity](projects/service-operations-capacity/) | Resource utilization and service delivery |
| [Prime Video catalog](projects/prime-video-content-intelligence/) | Historical catalog metadata, dashboards and data-quality limitations |

## Relevant background

| Experience | Business Analyst relevance |
|---|---|
| Business Development Analyst internship — ComputerLog | Collaborated with HR/IT on ShiftNPay requirements, tested caregiver workflows and documented onboarding-form gaps. |
| Graduate assistant — Montclair State | Tracked Excel certification participation and pass rates across four sections (155 students). |
| Business Analytics graduate coursework and credentials | SQL, Excel, Power BI, Tableau, Python; Celonis Academic Process Mining Fundamentals and INFORMS Foundations of Data Ethics. |

## How to review the work

- Open a case's README for the stakeholder question, data definition, findings, recommendations and limitations.
- For interactive HTML dashboards, download the file and open it locally in a browser. GitHub's file view does not run the dashboard. Visual previews are available for the featured process and UAT cases.
- The featured synthetic cases include source CSVs, SQL and verification scripts. Native BI reconstruction guides or published workbooks are identified in the relevant project documentation; an HTML prototype is not a native Power BI or Tableau workbook.
- Fictional data and simulated outcomes are labeled. Recommendations are proposed, not implemented; no production deployment or measured savings are claimed. Review and reproduce the work before presenting it professionally.

[Connect on LinkedIn](https://www.linkedin.com/in/khanmysha/)
