# Native BI dashboard build

The included HTML is an offline prototype, **not** a published Tableau or Power BI report. Recreate it using the steps below.

## Power BI
1. Import data.csv as **Fact**, set numeric columns to whole number and region to text, week to Date.
2. Create each measure individually from [powerbi-measures.dax](powerbi-measures.dax).
3. Create KPI cards for Scheduled hours, Undelivered hours, Delivery rate, Missed visit rate, Overtime hours. Create a bar chart by region for Undelivered hours and another for Delivery rate. Add a region slicer, plus a week date slicer.
4. Match the group-level values to summary.csv; use percent formatting for rates, currency for monetary amounts and 2 decimal places for ROAS.

## Tableau
Connect to data.csv and set the same types. Define calculated fields:

**Scheduled hours**
```
SUM([scheduled_hours])
```

**Undelivered hours**
```
SUM([scheduled_hours])-SUM([delivered_hours])
```

**Delivery rate**
```
SUM([delivered_hours])/SUM([scheduled_hours])
```

**Missed visit rate**
```
SUM([missed_visits])/SUM([scheduled_visits])
```

**Overtime hours**
```
SUM([overtime_hours])
```

Create one sheet per KPI, a horizontal bar chart by region for Undelivered hours, and a second sheet for Delivery rate. Place in a 1200×800 dashboard with KPI strip, grouped charts and a visible region filter applied across sheets. Verify against summary.csv. Publish only these fictional records.

## Validation rules
All records represent invented weekly aggregates, not patient, worker or employer records. Undelivered hours are a capacity signal, not a clinical outcome. Check demand, travel and cancellations before changing staffing.
