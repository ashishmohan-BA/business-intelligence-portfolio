# Data provenance
Source: Iranian Churn [Dataset]. (2020). UCI Machine Learning Repository. https://doi.org/10.24432/C5JW3Z
Official catalog: https://archive.ics.uci.edu/dataset/563/iranian+churn+dataset
License: Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).

The included CSV was retrieved from the public mirror https://github.com/Dhunsheth/customer-churn-analysis/blob/main/Customer%20Churn.csv (Git blob 56cc953f51afe729538783c7e16627bb9dd71ac3). It is a copy of the published dataset, not generated or augmented. The official UCI file was not independently downloaded for byte-by-byte comparison. Source headers and records have been retained as returned by the mirror; training normalizes column names and removes exact duplicate records in memory. See reports/raw_data_audit.json for computed counts.

UCI describes customer usage attributes aggregated over nine months, with churn measured at the end of month twelve. No calendar dates or direct customer identifiers are available, so chronological and customer-ID-based validation are not possible.

## Data dictionary
| Raw field | Meaning |
|---|---|
| Call Failure | Failed calls |
| Complains | Complaint indicator (0/1) |
| Subscription Length | Subscription duration in months |
| Charge Amount | Ordinal charge category |
| Seconds of Use | Total call duration in seconds |
| Frequency of use | Number of calls |
| Frequency of SMS | Number of messages |
| Distinct Called Numbers | Number of unique dialed numbers |
| Age Group | Ordinal age group; excluded from primary model |
| Tariff Plan | Plan category (1 or 2) |
| Status | Active/inactive; excluded conservatively |
| Age | Age in years; excluded from primary model |
| Customer Value | Derived value, formula unspecified; excluded conservatively |
| Churn | Target, 1 = churn |

No customer names, employer information or private records are used.
