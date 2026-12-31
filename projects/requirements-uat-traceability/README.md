# ReturnFlow | Requirements & UAT sign-off

**Business analyst case study · requirements elicitation · MoSCoW · traceability · UAT · release risk**

> Can a fictional e-commerce retailer safely launch self-service returns? The answer in this simulation is **no-go**: all requirements are mapped, but four critical business requirements are not signed off.

![ReturnFlow executive sign-off preview](preview.svg)

[Download interactive dashboard](dashboard.html) (open locally) · [Requirements](requirements.csv) · [UAT evidence](uat_cases.csv) · [Defects](defects.csv) · [Reproduce results](verify.py)

## Decision in 30 seconds

| KPI | Result | Interpretation |
|---|---:|---|
| Requirements mapped | 12/12 (100%) | Every requirement has at least one test; coverage does not mean acceptance. |
| Tests executed | 22/24 (91.7%) | Pass or fail only; one blocked and one not run are excluded. |
| Executed pass rate | 18/22 (81.8%) | Failed tests are included in the denominator. |
| Must requirements accepted | 4/8 (50%) | A requirement passes only when **all** mapped tests pass. |
| Critical/high unresolved defects | 3 | A critical duplicate return, two high-risk policy/refund defects. |

### Recommended decision: NO-GO
The simulated release rule is all Must requirements passed **and** zero unresolved Critical/High defects. Prioritize D02 (duplicate active return), D03 (incorrect refund for partial return) and D01 (return-window boundary). Remove the R08 payment-gateway testing blocker before sign-off. Retest the mapped cases plus adjacent scenarios; do not silently waive incomplete mandatory criteria.

## Business analyst workflow
1. **Scope and stakeholders.** A fictional online store wants a self-service request and agent exception queue. Customer Operations owns intake; Policy owns eligibility; Finance owns refunds; Engineering owns integration; Compliance owns audit access.
2. **Requirements and acceptance.** Document 12 testable requirements with accountable roles and MoSCoW priority. Eight Must, three Should, one Could. Scope excludes warehouse receiving, card handling and actual money transfer.
3. **Future-state flow.** Verify purchaser → check window/item → collect reason → create or reuse reference → review/route refund → notify customer → audit transition. Exceptions route to review; failed validation remains recoverable.
4. **Validate before release.** Match each requirement to two UAT cases, including boundary, negative and exception conditions. Trace failures to unique defects, keep blocked/not-run tests visible, and apply a transparent launch gate.

## How to run and inspect
- Download dashboard.html and open in a browser. Workstream and status filters change the requirement list; full-release KPIs and gate stay fixed to avoid misleading filtered release decisions.
- Run `python3 verify.py` in this folder to check IDs, defect links, statuses and results. The standard library is sufficient.
- Optionally use SQLite with the CSVs and `analysis.sql`. Every metric is available from the three source CSVs.

## Interview walkthrough
**Question:** Why isn't 100% traceability enough? Explain that linked tests can still fail or be blocked. Point to R05/T09/D02, then explain why duplicate submissions are a launch blocker even if most tests pass. Demonstrate your UAT gate, then describe the recommendation, remediation owner and retest plan.

**Honesty and limits:** This is an AI-assisted, fictional practice case with synthetic data, requirements, defects and execution status. It is not a real employer project, not a live tested returns platform, and not an actual business outcome. Mysha should reproduce the calculation and understand the example before referring to it in an interview. No customer or employer information is used.

## Expanded edition: two-cycle release control tower

[Open ReturnFlow v2](v2/) · [Download dashboard](v2/dashboard.html) · [Reproduce metrics](v2/verify.py)

Separate synthetic scenario: 18 requirements, 54 test cases, 108 simulated execution records, seven distinct defects. Executed-pass rate improves from 87.8% to 96.2%, but two unresolved Critical/High defects and three incomplete Must requirements keep the RC2 gate at **NO-GO**. Initial v1 data and metrics above are unchanged.
