# Beyond late orders: choose where to investigate

**Decision:** If you are the operations manager, should you investigate the workflow with the most late orders or the one accumulating the most time beyond target?

![Two measures, different priorities](priority.svg)

## Results
This is a derived analysis of the existing **fictional, AI-assisted** v2 [order-to-cash case summary](../case_summary.csv). It does not add new real or simulated orders; it develops a new decision metric. The cohort contains 480 simulated orders, of which 456 are complete. Open and cancelled orders are excluded from cycle-time measures, not from the original disposition report. The illustrative internal threshold is 48 hours.

| Process variant | Completed orders | Late orders | Late rate | Excess hours |
| --- | ---: | ---: | ---: | ---: |
| Credit hold only | 82 | 75 | 91.5% | 1,201 |
| Invoice correction only | 89 | 82 | 92.1% | 1,003 |
| Both exceptions | 25 | 25 | 100.0% | 919 |
| Straight-through | 260 | 7 | 2.7% | 15 |
| **Total** | **456** | **189** | **41.4%** | **3,138** |

**Late count** = number of completed orders that took more than 48 hours. **Excess hours** = sum of MAX(cycle hours − 48, 0) across the completed orders. For example, a 60-hour order contributes one late order and 12 excess hours.

- Invoice correction only has the most late orders (82): prioritize it if reducing the number of breached orders is the main objective.
- Credit hold only has the most descriptive excess hours (1,201): prioritize it if investigating the largest accumulated time beyond target is the objective.
- Both-exception orders are a smaller group (25), but every one breached the target. Escalate this path to understand whether controls interact.
- Do not interpret excess hours as staff hours, money, recoverable time or a causal impact. The patterns are features of synthetic inputs; a real root-cause check would confirm the business process, reasons, capacity and order mix.

## What a Business Analyst recommends
Define the objective with the process owner first. Then document queue reasons and ownership, compare invoice corrections by reason, and test an agreed escalation/checklist rule in a small pilot. Measure both the late-order count and the excess hours; maintain appropriate controls for correct credit decisions. Avoid claiming either control will reduce the figures before the pilot is measured.

### Interview practice
**Question:** Why can the same dashboard recommend different priorities?

**Answer:** “A count tells me how often a problem happens. Time beyond target tells me how large the delays are. I would confirm which business objective matters before recommending where to investigate.”

Try this: an order takes 72 hours against a 48-hour target. How many late orders and extra hours does it contribute? (One order, 24 hours.)

## Reproduce
Run `python3 reproduce.py` in this folder. The Python standard library reads the parent CSV, runs [SQLite SQL](priority.sql), validates all 456 completed rows and independently reconciles 189 late orders and 3,138 excess hours, then writes [priority_results.csv](priority_results.csv). Source blob on December 31, 2026: `ea4cfdcef9ee6a7de024eee7f9ccc577796a4caa`. No new source data, client information, live Celonis execution or measured business savings.
