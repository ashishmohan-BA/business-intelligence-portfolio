"""Synthetic wait-time regression and median baseline comparison."""
import random
from sklearn.ensemble import RandomForestRegressor
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

rng = random.Random(42)
X,y=[],[]
for _ in range(1800):
    queue, staff, peak = rng.randint(1,18),rng.randint(1,6),rng.randint(0,1)
    X.append([queue,staff,peak])
    y.append(max(0, 4+5*queue/staff+7*peak+rng.gauss(0,4)))
xtr,xte,ytr,yte=train_test_split(X,y,test_size=.25,random_state=42)
for name, model in [("median",DummyRegressor(strategy="median")),("random_forest",RandomForestRegressor(n_estimators=100,min_samples_leaf=8,random_state=42))]:
    model.fit(xtr,ytr)
    print(name, "MAE minutes:", round(mean_absolute_error(yte,model.predict(xte)),2))
