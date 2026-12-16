# Power BI implementation guide

Run `python build.py`, then use **Get Data → Text/CSV** to load both exports. The runnable dashboard in this project is HTML. This guide and the verified CSV exports are provided for rebuilding the same views in Power BI Desktop; no PBIX is included.

| Table name | Grain | Types |
|---|---|---|
| Attendance | Basis + month + weekday + local appointment start hour | Basis/month text; weekday/hour and counts/minutes whole numbers |
| Payments | State + CDT code + period | State/code/period/service/quality text; claim lines whole; paid fixed decimal |

Leave these tables disconnected. On the attendance page, use a single-select Basis slicer defaulted to **published**. On the Payments page, use a single-select procedure slicer defaulted to **D0120**. Do not synchronize slicers across the two pages. Use weekday numbers 0–6 with Monday first and sort weekday labels by number.

```dax
Bookings =
IF(HASONEVALUE(Attendance[basis]), SUM(Attendance[bookings]))

No-show Rate =
IF(HASONEVALUE(Attendance[basis]),
   DIVIDE(SUM(Attendance[no_shows]), SUM(Attendance[bookings])))

Hours Associated with No-shows =
IF(HASONEVALUE(Attendance[basis]), DIVIDE(SUM(Attendance[no_show_minutes]), 60))

Share of Scheduled Minutes =
IF(HASONEVALUE(Attendance[basis]),
   DIVIDE(SUM(Attendance[no_show_minutes]), SUM(Attendance[booked_minutes])))

Paid Per Claim Line =
IF(HASONEVALUE(Payments[state]) && HASONEVALUE(Payments[code]) &&
   HASONEVALUE(Payments[period]), SELECTEDVALUE(Payments[paid]))
```

Attendance page: four KPI cards, a column chart by start hour, and a weekday × hour detail table sorted by affected hours. Set a visual-level minimum of 30 bookings on that detail table. Finance page: a procedure selector, then a market matrix with the payment benchmark, published line count and source quality flag. Keep grand totals off on the market matrix, or leave the rate measure blank at the total by design.

Default-state QA: attendance shows 196,018 booked rows and 42.68% no-show rate at two decimal places. The distinct-row sensitivity shows 156,613 booked rows. Payments shows Kentucky D0120 at $25.48 and the U.S. benchmark at $29.64; changing the procedure must not change attendance figures.
