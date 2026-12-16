# Dental Revenue Leakage Analysis: Schedule Exposure & Payments

**A BI case study for a dental operations manager.** Which appointment blocks should scheduling staff review first, and what do published U.S. Medicaid dental payments look like by procedure? The two questions belong in one dashboard but not in one joined fact table.

![Project findings: appointments, no-show rate, associated scheduled hours and Kentucky versus U.S. Medicaid paid per line](preview.svg)

[Download the interactive dashboard](dashboard.html) using GitHub’s **Download raw file** button, then open the HTML file locally. No account, server or package installation is required. [Power BI model and measures](power-bi.md) · [SQL metric logic](metrics.sql) · [Reproduction script](build.py)

## The decision

Start with **Sunday at 18:00** in this Riyadh clinic: the largest weekday/start-hour block by scheduled hours associated with no-shows, **1,706.8 hours** across 2019. It stays first when exact repeated rows are excluded as a sensitivity check (**1,372.4 hours**). That makes it a reasonable first block for a confirmation pilot, not evidence that those hours would have been recovered.

For the pilot, compare affected hours per 100 scheduled hours with comparable weeks or control blocks. In a clinic's own system, also record whether a released slot is refilled, whether the replacement visit is completed, and the actual posted net production. The public files cannot measure any of those outcomes.

For the finance view, the default procedure is **D0120**. The published 2023 volume-weighted Medicaid payment per claim line is **$25.48 in Kentucky** versus **$29.64 in the U.S. benchmark**. This is an independent U.S. payer comparison, not a price applied to an appointment in Riyadh.

## Sources and scope

| Source | What is used | What it cannot establish |
|---|---|---|
| Alabdulkarim et al. (2022), *Predicting no-shows for dental appointments*. [PeerJ paper](https://doi.org/10.7717/peerj-cs.1147), [supplement CSV DOI](https://doi.org/10.7717/peerj-cs.1147/supp-1), [download mirror](https://pmc-oa-opendata.s3.amazonaws.com/PMC9680883.1/peerj-cs-08-1147-s001.csv). | 196,018 published appointment records, one Riyadh clinic, 2019. Use appointment date, local start hour, scheduled duration and attendance status. | No billing, confirmed chair occupancy, backfill, cancellation event or patient follow-up identifiers. |
| Kaya / Real Dental Costs, [Medicaid paid per claim line](https://doi.org/10.17632/fy2cv46ybz.1), [download CSV](https://realdentalcosts.com/data/medicaid-dental-paid-by-state-2018-2024.csv), [methodology](https://realdentalcosts.com/en/methodology/). CC BY 4.0; derived from CMS T-MSIS and NPPES. | 2023 published benchmark rows for Kentucky, Indiana, Ohio, Tennessee and the national benchmark. Retain the procedure code, amount per line, published claim-line count and source quality flag. | Not billed charges, a fee schedule, an individual claim, or the same clinic or country as the attendance table. |

The dashboard republishes only aggregate attendance cells and a filtered subset of the cited, aggregate payment data. No appointment-level records, demographics or provider identifiers are checked in. Source file SHA-256 hashes are pinned in the build script for reproducibility.

## Metric definitions and checks

- **No-show rate:** non-attended appointment rows divided by all booked rows in the filter.
- **Scheduled hours associated with no-shows:** scheduled minutes for non-attended rows divided by 60. This is exposure, not confirmed idle time. The file cannot identify overlapping chairs or refilled slots.
- **Share of booked minutes:** non-attended scheduled minutes divided by all scheduled minutes. Dividing the summed minutes avoids averaging percentages across time blocks.
- **Paid per claim line:** the publisher's state/procedure/year weighted benchmark in USD. Do not sum or average it across procedures or combine it with the Riyadh schedule. Missing benchmark cells remain missing; a reported zero stays zero.
- **Controls:** 196,018 source rows, 83,663 non-attended rows, 7,054,970 scheduled minutes, and 3,049,845 minutes associated with no-shows. The build ties both analysis populations back to SQLite source totals and checks payment benchmark keys and selected coverage.
- **Repeat-row sensitivity:** 39,405 rows repeat an exact full source-row signature. Retain all rows by default because the dataset has no appointment identifier to prove which repetitions are erroneous. The alternate filter shows how conclusions change when exact records are collapsed.

## Reproduce

From this directory, run `python build.py` (Python 3.10+, no third-party dependencies). It downloads the pinned sources to `raw/`, validates them, and writes `reports/dashboard.html`, two import-ready CSVs, and `reports/audit.json`. Use `python build.py --data-dir /path/to/csvs` if the source files are already downloaded as `appointments.csv` and `medicaid.csv`. Outputs are aggregated; generated files are ignored by default.

Run `node test-dashboard.cjs` after building to verify the rendered dashboard logic with the generated data, without browser dependencies.
