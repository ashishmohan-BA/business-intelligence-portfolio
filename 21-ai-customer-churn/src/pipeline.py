"""Reproducible churn model. Run from the project directory: python -m src.pipeline."""
from pathlib import Path
import json
import platform
import re
import numpy as np
import pandas as pd
import sklearn
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import joblib
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.metrics import (average_precision_score, roc_auc_score, precision_score,
    recall_score, f1_score, confusion_matrix, brier_score_loss, precision_recall_curve,
    roc_curve, balanced_accuracy_score)
from sklearn.inspection import permutation_importance

ROOT = Path(__file__).resolve().parents[1]
SEED = 42
FEATURES = ["call_failure","complains","subscription_length","charge_amount","seconds_of_use",
            "frequency_of_use","frequency_of_sms","distinct_called_numbers","tariff_plan"]
CATEGORICAL = ["complains","tariff_plan"]
NUMERIC = [c for c in FEATURES if c not in CATEGORICAL]

def load_data():
    raw = pd.read_csv(ROOT / "data/raw/customer_churn.csv", encoding="utf-8-sig")
    raw.columns = [re.sub(r"\s+", "_", c.strip().lower()) for c in raw.columns]
    assert len(raw) == 3150 and set(raw.churn.unique()) == {0,1}
    assert not raw[FEATURES + ["churn"]].isna().any().any()
    # Exact duplicates are excluded from model development; raw copy stays intact.
    df = raw.drop_duplicates().reset_index(drop=True)
    assert (df[NUMERIC] >= 0).all().all()
    assert set(df.complains.unique()) <= {0,1} and set(df.tariff_plan.unique()) <= {1,2}
    return raw, df

def split_data(df):
    # Group identical model feature vectors to avoid near-identical records across partitions.
    X, y = df[FEATURES], df.churn
    groups = pd.util.hash_pandas_object(X, index=False).to_numpy()
    outer = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEED)
    dev, test = next(outer.split(X,y,groups))
    inner = StratifiedGroupKFold(n_splits=4, shuffle=True, random_state=SEED+1)
    tr, va = next(inner.split(X.iloc[dev],y.iloc[dev],groups[dev]))
    train, val = dev[tr], dev[va]
    for a,b in [(train,val),(train,test),(val,test)]:
        assert not set(groups[a]) & set(groups[b])
    return train,val,test

def models():
    def preprocessor():
        return ColumnTransformer([("numeric",StandardScaler(),NUMERIC),
            ("categorical",OneHotEncoder(handle_unknown="ignore",sparse_output=False),CATEGORICAL)])
    return {
        "prior_baseline":make_pipeline(preprocessor(),DummyClassifier(strategy="prior")),
        "logistic_regression":make_pipeline(preprocessor(),LogisticRegression(max_iter=2000,random_state=SEED)),
        "random_forest":make_pipeline(preprocessor(),RandomForestClassifier(n_estimators=250,min_samples_leaf=5,random_state=SEED,n_jobs=-1)),
        "hist_gradient_boosting":make_pipeline(preprocessor(),HistGradientBoostingClassifier(max_iter=150,max_leaf_nodes=15,l2_regularization=1,random_state=SEED))
    }

def metrics(y,p,t):
    pred = p >= t
    return {"roc_auc":float(roc_auc_score(y,p)),"average_precision":float(average_precision_score(y,p)),
        "precision":float(precision_score(y,pred,zero_division=0)),"recall":float(recall_score(y,pred)),
        "f1":float(f1_score(y,pred,zero_division=0)),"balanced_accuracy":float(balanced_accuracy_score(y,pred)),
        "brier":float(brier_score_loss(y,p)),"confusion_matrix":confusion_matrix(y,pred,labels=[0,1]).tolist()}

def capacity_metrics(y,p,capacity=.2):
    k=max(1,int(np.ceil(len(y)*capacity)))
    top=np.argsort(-p,kind="stable")[:k]
    hits=int(np.asarray(y)[top].sum())
    prevalence=float(np.mean(y))
    return {"contacts":k,"observed_churn_in_top_k":hits,"precision_at_k":hits/k,
        "recall_at_k":hits/int(np.sum(y)),"lift_at_k":hits/k/prevalence}

def main():
    raw,df=load_data()
    train,val,test=split_data(df)
    X,y=df[FEATURES],df.churn
    out=ROOT/"reports"; out.mkdir(exist_ok=True)
    artifact=ROOT/"artifacts"; artifact.mkdir(exist_ok=True)
    summaries=[]
    fitted={}
    for name,model in models().items():
        model.fit(X.iloc[train],y.iloc[train])
        p=model.predict_proba(X.iloc[val])[:,1]
        summaries.append({"model":name,"validation_ap":average_precision_score(y.iloc[val],p),
                          "validation_roc_auc":roc_auc_score(y.iloc[val],p)})
        fitted[name]=model
    comparison=pd.DataFrame(summaries).sort_values("validation_ap",ascending=False)
    comparison.to_csv(out/"validation_comparison.csv",index=False)
    winner=comparison.loc[comparison.model!="prior_baseline","model"].iloc[0]
    model=fitted[winner]
    pv=model.predict_proba(X.iloc[val])[:,1]
    # Threshold chosen on validation only: target about 20% outreach, ties may change share.
    threshold=float(np.quantile(pv,.8))
    yt=y.iloc[test].to_numpy(); pt=model.predict_proba(X.iloc[test])[:,1]
    result={"selected_model":winner,"threshold":threshold,"test_metrics":metrics(yt,pt,threshold),
            "capacity_20_pct":capacity_metrics(yt,pt),"test_flagged_fraction":float(np.mean(pt>=threshold)),
            "counts":{"raw":len(raw),"deduplicated":len(df),"train":len(train),"validation":len(val),"test":len(test)},
            "test_prevalence":float(yt.mean()),"baseline_test_ap":float(yt.mean()),
            "versions":{"python":platform.python_version(),"sklearn":sklearn.__version__},
            "seed":SEED}
    (out/"test_metrics.json").write_text(json.dumps(result,indent=2))
    scores=X.iloc[test].copy()
    scores["row_id"]=test
    scores["observed_churn"]=yt
    scores["churn_score"]=pt
    scores["flagged_at_validation_threshold"]=(pt>=threshold).astype(int)
    scores.sort_values("churn_score",ascending=False).to_csv(out/"holdout_scores.csv",index=False)
    importance=permutation_importance(model,X.iloc[test],yt,scoring="average_precision",n_repeats=8,random_state=SEED,n_jobs=1)
    pd.DataFrame({"feature":FEATURES,"mean_ap_drop":importance.importances_mean,"std":importance.importances_std}).sort_values("mean_ap_drop",ascending=False).to_csv(out/"permutation_importance.csv",index=False)
    precision,recall,_=precision_recall_curve(yt,pt)
    fpr,tpr,_=roc_curve(yt,pt)
    fig,ax=plt.subplots(figsize=(6,4)); ax.plot(recall,precision,label=winner); ax.axhline(yt.mean(),ls="--",label="Prevalence"); ax.set(xlabel="Recall",ylabel="Precision",title="Holdout precision-recall"); ax.legend(); fig.tight_layout(); fig.savefig(out/"precision_recall.png",dpi=150); plt.close(fig)
    fig,ax=plt.subplots(figsize=(6,4)); ax.plot(fpr,tpr); ax.plot([0,1],[0,1],ls="--"); ax.set(xlabel="False positive rate",ylabel="True positive rate",title="Holdout ROC"); fig.tight_layout(); fig.savefig(out/"roc.png",dpi=150); plt.close(fig)
    df.groupby("complains").churn.agg(["count","mean"]).to_csv(out/"complaint_churn_summary.csv")
    joblib.dump({"model":model,"features":FEATURES,"threshold":threshold,"version":sklearn.__version__},artifact/"churn_model.joblib")
    print(json.dumps(result,indent=2))

if __name__=="__main__":
    main()
