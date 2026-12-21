# Retail operating review

**Should a retailer invest more in its web channel?** In this simulation, web orders generate 65.3% of revenue but only 52.0% of contribution. Late deliveries are also twice as common online. I would test fulfillment changes before increasing promotional spend.

[Download the interactive dashboard](https://github.com/myshakhan47/workforce-retention-analysis/raw/refs/heads/main/business/dashboard.html) and open the saved HTML file in a browser. Switch between four questions and choose a measure to redraw the chart.

## Sales and margin

| Channel | Orders | Revenue | Contribution | Margin |
|---|---:|---:|---:|---:|
| Web | 745 | $86,046 | $13,229 | 15.4% |
| Store | 455 | $45,756 | $12,205 | 26.7% |

[Sales SQL](sales.sql) · [Results](sales.csv)

Contribution is revenue less modeled variable cost. Margin divides total contribution by total revenue. A $2 saving on each web order would add $1,490 at unchanged volume and prices. Fixed costs are unavailable.

## Customer frequency

[Customer SQL](customers.sql) · [Results](customers.csv)

Grouping across both channels gives 546 distinct buyers. The 187 buyers with at least three orders generated $75,516 of $131,802. A buyer seen once may have purchased before the quarter. To measure repeat behavior fairly, follow each new buyer for the same 30 days and compare a randomized reminder group with a holdout.

## Delivery performance

[Delivery SQL](delivery.sql) · [Results](delivery.csv)

279 of 745 web deliveries and 83 of 455 store deliveries exceeded four days. The 19.2 percentage point gap uses rounded rates. Each late day counts toward operational workload. Web deliveries contributed 406 of 489 excess days. Collect pick, dispatch and arrival timestamps to locate delays.

## Recruitment funnel

[Hiring SQL](hiring.sql) · [Results](hiring.csv)

The board produced 277 applications but just 52 interviews. Referrals produced 67 interviews from 134 applications. Counts converge by hire stage at 19 board, 20 campus and 21 referral hires. Check job mix, reach and sourcing costs before reallocating spend. These are application-level aggregates for planning.

## Reproduce and inspect

Run `python build.py` in this directory with Python 3. The [script](build.py) creates two SQLite tables, executes four queries, checks totals and funnel order, and embeds the reports into [the template](template.html). No external libraries or network calls are required.

- [Orders](orders.csv) contains one row per delivered order. Buyer IDs can repeat. Revenue and variable cost are whole US dollars. Days are elapsed delivery days.
- [Applications](applications.csv) contains one row per completed application process. Interview, offer and hired are successive binary indicators. The tables have no shared key.
- Seed 47 fixes the simulation. Web orders have $15 more revenue, a $13 handling charge and one extra delivery day built into the generator. Interview probabilities vary by source. These assumptions drive the patterns and provide practice in interpreting KPIs. No employer data is used.
