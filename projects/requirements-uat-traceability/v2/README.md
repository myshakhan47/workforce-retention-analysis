# ReturnFlow v2 | Release readiness over two UAT cycles

**Business analysis · requirements management · negative/boundary testing · regression · defect triage · release decision**

[Download interactive release dashboard](dashboard.html) · [Requirements matrix](requirements.csv) · [Test scenarios](test_cases.csv) · [Execution history](execution_history.csv) · [Defect register](defect_register.csv)

![Executive sign-off preview](preview.svg)

**New release decision analysis:** [Regression testing — why a higher pass rate is not enough](release-change/) pairs all 54 test cases across cycles, identifies eight improvements and one regression, and includes a verified transition matrix and follow-up plan.

## Executive decision: keep release on hold
This expanded fictional scenario asks whether a self-service returns platform should be approved after two simulated user acceptance cycles. The two cycles share the same 18 requirements and 54 cases, so the metrics are directly comparable. The v1 project remains an earlier separate 12-requirement, 24-test scenario and is not merged into this history.

| Measure | RC1 | RC2 |
|---|---:|---:|
| Requirements mapped | 18/18 | 18/18 |
| Test cases | 54 | 54 |
| Execution events (both cycles) | 54 | 54 |
| Passed | 43 | 50 |
| Failed | 6 | 2 |
| Blocked | 3 | 1 |
| Not run | 2 | 1 |
| Executed pass rate | 43/49 = 87.8% | 50/52 = 96.2% |
| Must requirements passed | 4/11 | 8/11 |
| Unresolved Critical/High defects | 4 | 2 |
| Gate | NO-GO | NO-GO |

### What changed?
Five of the six RC1 defects pass retest in RC2. However, the network-retry scenario T29 exposes a new critical idempotency regression D07 despite the rapid-click scenario T09 passing. D05 remains high severity (refund SLA calculations) and R18 remains blocked by the test environment. R17 also has one deferred report test; a reporting sign-off remains incomplete even if it is not a Must. Improved pass rate alone doesn't authorize release.

### Triage and acceptance
| Priority | Owner | Action | Retest |
|---|---|---|---|
| D07 Critical | Engineering | Retain idempotency key on network retry | T09 + T29 |
| D05 High | Finance | Fix business-day calculations | T37–T39 |
| R18 blocker | Security | Supply permissions test environment | T52–T54 |
| R17 deferred | Analytics | Test late-arriving events | T49–T51 |

Gate definition: every Must must have all mapped tests passed, and there must be no failed test with an unresolved Critical/High defect. Pass rate uses Pass / (Pass + Fail); blocked and not run are tracked separately. One failing test or blocker prevents requirement acceptance. The cycle comparison identifies fixes, persistent issues and regression risk; it does not measure real-world financial benefit.

## Data and reproducibility
- 18 fictional requirements, 54 test scenarios (3 per requirement), 108 cycle-specific simulated execution records, and 7 distinct simulated defects.
- Run `python3 verify.py` from this folder. It checks unique IDs, foreign keys, complete per-cycle history, defect/test consistency, closure status and exact expected metrics.
- SQLite users can import the 4 CSVs with matching table names and execute `analysis.sql`.
- Download dashboard.html and open in a browser. Switch RC1/RC2, filter by workstream or requirement status, inspect execution evidence and reset. Gate and topline totals stay at selected-cycle scope, not filtered table scope.

## Interview: demonstrate release judgment
1. Explain the difference between requirements coverage and acceptance.
2. Compare the same 54 cases across release candidates.
3. Use R05 to demonstrate why a successful retest is not sufficient: T09 passed after the fix, while new regression T29 failed.
4. Walk through the recommendation, owner, acceptance criteria and retest plan. Changes in test status are simulated, not observed production results.

**AI-assisted, synthetic practice case.** All requirements, execution evidence and root causes are scenario assumptions, not actual employer records, operational incidents, code fixes, or a live system release. Mysha should reproduce and understand the example before discussing it professionally.
