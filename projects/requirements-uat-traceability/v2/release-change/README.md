# Regression testing | Why a higher pass rate is not enough

**Business decision:** Can a fictional online returns platform launch after its second round of user acceptance testing (UAT)?

![Pass count improved but a new critical regression remained](release-change.svg)

This extension uses the same 54 test scenarios and 108 simulated executions from the [existing ReturnFlow v2 case](../README.md). No real platform was tested and no new executions are asserted. It is an AI-assisted practice case.

## Compare the same test, not just two percentages

Rows represent the first release candidate (RC1) status; columns represent the second (RC2). Every test appears once.

| RC1 → RC2 | Pass | Fail | Blocked | Not run | RC1 total |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pass | 42 | 1 | 0 | 0 | 43 |
| Fail | 5 | 1 | 0 | 0 | 6 |
| Blocked | 2 | 0 | 1 | 0 | 3 |
| Not run | 1 | 0 | 0 | 1 | 2 |
| **RC2 total** | **50** | **2** | **1** | **1** | **54** |

Eight cases moved to Pass; one previously passing case failed. Net change: 43 + 8 − 1 = 50 passing tests. Forty-five cases did not change status. Executed-test pass rate rose from 43/49 (87.8%) to 50/52 (96.2%); the four remaining non-pass cases include a blocker and a deferred test which are excluded from the executed denominator, not from release readiness.

### One requirement, two paths
Requirement R05: one active return per order line, even if a customer submits more than once.

| Test | Scenario | RC1 | RC2 |
| --- | --- | --- | --- |
| T09 | Double-click Submit | Fail (D02) | Pass |
| T29 | Retry after the connection drops | Pass | Fail (D07, Critical) |

Even though T09 passed the retest, the other route now fails. This is a **regression**: something that previously passed is no longer working in the simulated outcome. The timestamps/defect notes describe scenario assumptions, not a proven technical root cause.

**NO-GO:** R05, R13 and R18 are mandatory requirements with incomplete acceptance in RC2. D07 and D05 are still open critical/high defects. R17 also has one deferred reporting test; do not hide that from stakeholders.

### Analyst handoff
1. Engineering: investigate duplicate-return retry logic (D07); retest both T09 and T29, plus the existing active-request case T10.
2. Finance: resolve D05 and verify all related business-day/refund tests (T37–T39).
3. Security: unblock access to the appropriate environment and run T52–T54.
4. Analytics: complete R17's delayed-arrival report test (T51), communicate its result.
5. Confirm that all mandatory acceptance criteria pass and critical/high defects are resolved before recommending a release. These are proposed next steps, not completed implementation.

## Interview exercise
If the pass rate is 96.2% but a new critical duplicate-return defect appears, would you launch? Why?

In plain English: a customer may click twice or retry after the connection drops. Both paths should avoid duplicate returns. Fixing one pathway isn't enough when a different pathway breaks. This is why a business analyst reviews requirements and exceptions, not only a dashboard number.

## Reproduce
Run `python3 reproduce.py` from this folder, or inspect [the comparison SQL](compare_cycles.sql), [the 54 matched test rows](test_status_changes.csv), and [the transition matrix](transition_matrix.csv). The script loads the existing four CSVs from the parent folder, verifies unique (cycle, test) pairs, reconciles both cycle counts and checks the regression and remaining non-pass cases. No external packages required.
