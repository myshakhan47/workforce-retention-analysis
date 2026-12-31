# Order-to-cash | Process Mining Case

**Business question:** Which workflow bottlenecks should an operations manager investigate first to improve timely payments?

> Celonis-inspired independent analytics case using **synthetic data** and AI-assisted implementation. No real company, client, or live Celonis system was used.

![Order-to-cash overview](overview.svg)

[Download interactive dashboard](dashboard.html) — save the HTML file and open it locally; GitHub renders this source as a file, not a running dashboard.

## Expanded v2 — six-month simulation

[Explore the larger v2 project](v2/README.md) — **480 synthetic orders, 3,180 timestamped events**, six order cohorts, channel and priority comparisons, and completed/open/cancelled distinctions. The [expanded offline dashboard](v2/dashboard.html) adds segment filters, disposition, trend, variant, and transition analysis. v1 below is preserved as the beginner-friendly case. The two simulations are independent, not a measured improvement.

## Executive findings

| Metric | Value |
|---|---:|
| Completed orders | 120 |
| Event log rows | 816 |
| Mean elapsed cycle time | 45.28 h |
| Orders exceeding a hypothetical 48h target | 49 / 120 (40.8%) |
| Credit hold cases | 36 / 120 (30.0%) |
| Invoice correction cases | 30 / 120 (25.0%) |

Four mutually exclusive paths: straight-through **66**, credit hold only **24**, invoice rework only **18**, both **12**. The longest observed mean transition is Credit hold → Credit approved (20.14 h across 36 occurrences). Invoice issued → Payment received represents more total elapsed time (1,680 h across 120 occurrences), but could reflect planned payment terms rather than avoidable delay.

## Analyst deliverables

- [event_log.csv](event_log.csv) — case ID, sales channel, sequential activity number, activity name and UTC timestamp. All cases are completed; no customer details.
- [analysis.sql](analysis.sql) — case-level cycle time, target compliance, variants and transition waits using window functions.
- [transition_summary.csv](transition_summary.csv) — expected values by directly-follows pair.
- [validate.py](validate.py) — independent checks for sequence, event order, distinct IDs, variant counts and KPI reconciliation.
- [dashboard.html](dashboard.html) — offline interactive filters for channel and process variant.

### Business recommendation

Investigate why cases stay in the credit-hold queue; then pilot an approval SLA, owners and escalation triggers. Compare corrected invoices against their root-cause categories; test a pre-invoice validation checklist. Track elapsed time, the proportion over 48 hours and correction rate before and after the pilot.

No savings, causal effects or intervention outcomes were calculated. Event-to-event elapsed time includes waiting and is not active handling time. The 48-hour target and scenarios are illustrative.

### Interview walkthrough (30 seconds)

“I wanted to see the actual paths orders take, not just the documented ideal process. I grouped timestamped events by order ID, calculated order-level elapsed time, and used directly-follows transitions to compare waiting time. In this simulated case, 49 of 120 orders missed a hypothetical 48-hour target, and the credit approval queue had the highest average elapsed wait. I would confirm causes with the process owner before proposing changes.”

### Reproduce

Run `python3 validate.py` (standard library only). To run the SQL, use SQLite 3.25+ in this folder; use `.mode csv`, `.import event_log.csv events`, and `.read analysis.sql`. Download/open dashboard.html locally. It contains a self-contained copy of the event data. Case IDs are simulated, not actual orders.

**Relevant skills:** process mapping, requirements interpretation, event logs, SQL aggregation/window functions, SLA metrics, exception analysis, operational recommendations. The actual Celonis course/certificate is a separate credential; this project demonstrates related concepts outside that platform.