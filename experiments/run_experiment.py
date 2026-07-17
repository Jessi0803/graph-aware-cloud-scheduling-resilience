from src.data_generator import generate
from src.features import build_features
from src.baseline import schedule
from src.model import Predictor
from src.policy import resilient_policy
from src.evaluation import evaluate

df=generate()
x=build_features(df)
X=x[['load','risk','failure','dependency_pressure','combined_risk']]

m=Predictor()
m.fit(X,df.latency)
pred=m.predict(X)

print("Baseline:",evaluate(df.latency,schedule(df.load)))
print("Graph-aware:",evaluate(df.latency,resilient_policy(pred,x.combined_risk)))
