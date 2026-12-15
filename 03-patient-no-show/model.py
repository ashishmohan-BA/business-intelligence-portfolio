"""Synthetic no-show classification; no real patient information."""
import random
import math
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = random.Random(42)
X, y = [], []
for _ in range(3000):
    lead, prior, reminder = rng.randint(1,30), rng.randint(0,4), rng.randint(0,1)
    probability = 1 / (1 + math.exp(-(-2.5 + .05*lead + .65*prior - .8*reminder)))
    X.append([lead, prior, reminder])
    y.append(int(rng.random() < probability))
xtr,xte,ytr,yte = train_test_split(X,y,test_size=.25,random_state=42,stratify=y)
model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(xtr,ytr)
p = model.predict_proba(xte)[:,1]
print({"roc_auc":round(roc_auc_score(yte,p),3),"average_precision":round(average_precision_score(yte,p),3),"brier":round(brier_score_loss(yte,p),3),"test_prevalence":sum(yte)/len(yte)})
# Synthetic signal is intentionally embedded; this is not evidence of clinical effectiveness.
