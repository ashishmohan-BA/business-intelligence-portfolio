"""Local Streamlit BI dashboard; run training before launching."""
from pathlib import Path
import json
import pandas as pd
import streamlit as st
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title="Customer Retention Intelligence",layout="wide")
st.title("Customer Retention Intelligence")
st.caption("UCI Iranian Churn | Historical holdout demonstration, not live customer scoring")
metrics_file=ROOT/"reports/test_metrics.json"
if not metrics_file.exists():
    st.info("Run python -m src.pipeline first.")
    st.stop()
m=json.loads(metrics_file.read_text())
a,b,c,d=st.columns(4)
a.metric("Holdout records",m["counts"]["test"])
b.metric("Average precision",f'{m["test_metrics"]["average_precision"]:.3f}')
c.metric("Recall at 20% capacity",f'{m["capacity_20_pct"]["recall_at_k"]:.1%}')
d.metric("Lift at 20% capacity",f'{m["capacity_20_pct"]["lift_at_k"]:.2f}x')
st.subheader("Model comparison: validation data only")
st.dataframe(pd.read_csv(ROOT/"reports/validation_comparison.csv"),hide_index=True)
a,b=st.columns(2)
a.image(str(ROOT/"reports/precision_recall.png"))
b.image(str(ROOT/"reports/roc.png"))
st.subheader("Drivers of model performance")
st.bar_chart(pd.read_csv(ROOT/"reports/permutation_importance.csv").set_index("feature")["mean_ap_drop"])
st.caption("Permutation importance is predictive association, not causal evidence.")
st.subheader("Retention outreach queue")
scores=pd.read_csv(ROOT/"reports/holdout_scores.csv")
pct=st.slider("Outreach capacity (%)",5,50,20)
k=max(1,int((len(scores)*pct+99)//100))
queue=scores.nlargest(k,"churn_score")
st.write(f"Historical demonstration: {k} ranked rows; {int(queue.observed_churn.sum())} observed churn outcomes.")
st.dataframe(queue[["row_id","churn_score","complains","subscription_length","tariff_plan","observed_churn"]],hide_index=True)
st.download_button("Export ranked holdout queue",queue.to_csv(index=False),"retention_queue.csv","text/csv")
st.warning("Historical outcomes are shown solely for retrospective evaluation; model scores are not guaranteed calibrated probabilities or causal retention uplift.")
