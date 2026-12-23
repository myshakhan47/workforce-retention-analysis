# Native BI dashboard build

The included HTML is an offline prototype, **not** a published Tableau or Power BI report. Recreate it using the steps below.

## Power BI
1. Import data.csv as **Fact**, set numeric columns to whole number and supplier to text.
2. Create each measure individually from [powerbi-measures.dax](powerbi-measures.dax).
3. Create KPI cards for Invoice value, Open overdue exposure, Overdue open invoice rate, Average paid cycle days. Create a bar chart by supplier for Open overdue ($) and another for Overdue invoice rate. Add a supplier slicer, plus an issue slicer.
4. Match the group-level values to summary.csv; use percent formatting for rates, currency for monetary amounts and 2 decimal places for ROAS.

## Tableau
Connect to data.csv and set the same types. Define calculated fields:

**Invoice value**
```
SUM([invoice_amount])
```

**Open overdue exposure**
```
SUM([overdue_amount])
```

**Overdue open invoice rate**
```
SUM(IF [overdue_amount]>0 THEN 1 ELSE 0 END)/SUM(IF [paid]=0 THEN 1 ELSE 0 END)
```

**Average paid cycle days**
```
AVG(IF [paid]=1 THEN [cycle_days] END)
```

Create one sheet per KPI, a horizontal bar chart by supplier for Open overdue ($), and a second sheet for Overdue invoice rate. Place in a 1200×800 dashboard with KPI strip, grouped charts and a visible supplier filter applied across sheets. Verify against summary.csv. Publish only these fictional records.

## Validation rules
Negative days_to_due means past due on the fictional reporting snapshot. Unpaid invoices have cycle_days=0 as a placeholder and are excluded from average paid cycle time. Exposure is not loss.
