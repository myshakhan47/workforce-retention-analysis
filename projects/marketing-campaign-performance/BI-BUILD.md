# Native BI dashboard build

The included HTML is an offline prototype, **not** a published Tableau or Power BI report. Recreate it using the steps below.

## Power BI
1. Import data.csv as **Fact**, set numeric columns to whole number and channel to text, week to Date.
2. Create each measure individually from [powerbi-measures.dax](powerbi-measures.dax).
3. Create KPI cards for Revenue, Spend, ROAS, CAC, CTR. Create a bar chart by channel for Revenue and another for ROAS. Add a channel slicer, plus a week date slicer.
4. Match the group-level values to summary.csv; use percent formatting for rates, currency for monetary amounts and 2 decimal places for ROAS.

## Tableau
Connect to data.csv and set the same types. Define calculated fields:

**Revenue**
```
SUM([revenue])
```

**Spend**
```
SUM([spend])
```

**ROAS**
```
SUM([revenue])/SUM([spend])
```

**CAC**
```
SUM([spend])/SUM([customers])
```

**CTR**
```
SUM([clicks])/SUM([impressions])
```

Create one sheet per KPI, a horizontal bar chart by channel for Revenue, and a second sheet for ROAS. Place in a 1200×800 dashboard with KPI strip, grouped charts and a visible channel filter applied across sheets. Verify against summary.csv. Publish only these fictional records.

## Validation rules
ROAS means attributed revenue per advertising dollar; it is not profit or incremental revenue. Compare CAC and volume alongside ROAS. A controlled incrementality test is needed before reallocating budget.
