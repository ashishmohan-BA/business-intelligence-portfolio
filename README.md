# Business Intelligence & Analytics Portfolio

**Ashish Mohan | BI Analyst · Healthcare Analytics · Data & Decision Support**

Twenty compact, reproducible analytics case studies using original fictional data, plus an AI predictive modeling project using a real public UCI dataset. The portfolio emphasizes business questions, metric definitions, SQL, data quality and operational decisions. Selected cases include Python ML/statistics and DAX examples. All results are portfolio demonstrations, not employer results.

## Run all 20 projects

Python 3.10+ and SQLite (included with Python). From the repository root:

```bash
python run.py
```

Generated CSV files are placed in `outputs/`. Run one case by passing its folder name. The runner checks output cardinality and selected business invariants. GitHub Actions is configured to execute the SQL suite on pushes. Optional ML examples require `pip install -r requirements-ml.txt`.

## Project catalog

| Project | Focus |
| --- | --- |
| [Healthcare Operations Scorecard](01-healthcare-operations/) | Healthcare BI / Power BI / SQL |
| [Dental Revenue Cycle & Aging](02-revenue-cycle/) | Healthcare finance / SQL / Tableau |
| [Patient No-Show Risk](03-patient-no-show/) | Python / machine learning / SQL |
| [Patient Waiting Time Prediction](04-wait-time/) | Python / regression / healthcare |
| [Marketing ROI & Multi-Touch Attribution](05-marketing-attribution/) | SQL / ETL / attribution |
| [Workforce Vacancy & Revenue Exposure](06-workforce-vacancy/) | Workforce analytics / Power BI |
| [CRM vs Warehouse Reconciliation](07-source-reconciliation/) | SQL / data quality / ETL |
| [Manufacturing OEE & Downtime](08-manufacturing-oee/) | Operations / SAP-style data / SQL / BI |
| [Inventory & Supply Chain Analytics](09-inventory/) | SQL / inventory / operations |
| [FP&A Budget vs Actual](10-financial-planning/) | SQL / DAX / financial analysis |
| [Customer Retention & Cohorts](11-retention-cohort/) | SQL / cohort analysis / Tableau |
| [Sales Forecast & Baseline Backtest](12-sales-forecast/) | SQL / forecasting / Python |
| [Dimensional Warehouse & dbt Design](13-dimensional-model/) | SQL / dimensional modeling / dbt |
| [Incremental ELT & Late Arriving Data](14-incremental-elt/) | SQL / pipelines / Fabric concepts |
| [Data Quality & SLA Monitoring](15-data-quality/) | SQL / governance / observability |
| [Healthcare Claims Denial Analytics](16-claims-denials/) | SQL / healthcare revenue / BI |
| [A/B Testing & Conversion Analytics](17-experimentation/) | SQL / statistics / Python |
| [Contact Center Performance](18-contact-center/) | SQL / operations / Tableau |
| [Governed Semantic Model & RLS](19-semantic-security/) | Power BI / DAX / access controls |
| [Executive KPI Narrative & Decision Support](20-executive-kpi/) | SQL / BI automation / governed analytics |

## Flagship AI project (real public data)

[21. AI Customer Churn Prediction & Retention Intelligence](21-ai-customer-churn/) — 3,150 real historical customer records; model comparison, holdout evaluation, feature importance, Streamlit dashboard and CI training.

## Recommended review path
Start with healthcare operations, CRM reconciliation, marketing attribution, dimensional modeling, incremental ELT and no-show risk. Each folder includes the business question, SQL, a reproducible result and a dashboard design. Power BI/Tableau design notes are specifications, not published native workbooks. Cloud/dbt examples are local prototypes or design references, not deployed integrations.

## Data ethics
Projects 01–20 use fictional data. Project 21 uses attributed public UCI data. No private patient records, company systems, credentials or proprietary code. Predictive examples are educational and not validated for clinical use.
