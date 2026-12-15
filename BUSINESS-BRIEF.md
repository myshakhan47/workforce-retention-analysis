# Decision brief | Workforce Retention

**Stakeholder:** An HR business partner reviewing where to spend one week investigating departures.

**Decision:** Start with Customer Support for the highest observed share (25.0%), and include Operations because it has the most departures (22 versus 19). A rate answers “how common?” A count answers “how many?” Use both before prioritizing.

**Metrics and grain:** One row per employee in the opening cohort. The numerator is departures during the hypothetical quarter. The denominator is opening-cohort employees with a known quarter outcome in the department. Report percentage points for differences, not percent change. Do not use this measure for company-wide annual turnover.

**Controls:** Unique employee IDs; valid outcome values 0, 1, or null; clear separation of missing department, missing outcome, and groups excluded by the reporting rule. Re-run the query with support thresholds of 10, 20, and 30, and compare which groups are visible. With a cutoff of 10, People becomes visible (3 of 15, 20.0%); this is why the cutoff should be chosen before reviewing results.

**Next evidence:** Ask for multiple quarters, reconciled headcount, transfers, and voluntary vs. involuntary exit reasons. Restrict any real employee-level data; publish aggregates only after privacy review. Do not use this small fictional exercise to make decisions about an individual.

**Practice out loud:** “Why did you choose known outcomes as the denominator?” Then explain how exclusion could bias the result if missing outcomes aren't random. Run the 12-row example and explain why changing WHERE and HAVING produces different effects.
