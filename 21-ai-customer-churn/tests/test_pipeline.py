import numpy as np
from src.pipeline import load_data, split_data, models, FEATURES, capacity_metrics

def test_data():
    raw,df=load_data()
    assert len(raw)==3150 and int(raw.churn.sum())==495
    assert len(df)==2850
    assert len(FEATURES)==9

def test_partition_and_predictions():
    _,df=load_data()
    tr,va,te=split_data(df)
    assert len(tr)+len(va)+len(te)==len(df)
    for ix in [tr,va,te]:
        assert set(df.iloc[ix].churn)=={0,1}
    model=models()["logistic_regression"]
    model.fit(df.iloc[tr][FEATURES],df.iloc[tr].churn)
    p=model.predict_proba(df.iloc[te][FEATURES])[:,1]
    assert np.isfinite(p).all() and ((0<=p)&(p<=1)).all()
    result=capacity_metrics(df.iloc[te].churn.to_numpy(),p)
    assert 0<=result["recall_at_k"]<=1
