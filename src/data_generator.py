import numpy as np
import pandas as pd

def generate(n=2000,seed=42):
    np.random.seed(seed)
    load=np.random.uniform(100,800,n)
    risk=np.random.uniform(0,1,n)
    failure=np.random.binomial(1,risk)
    latency=50+0.12*load+80*risk+40*failure+np.random.normal(0,8,n)
    return pd.DataFrame({"load":load,"risk":risk,"failure":failure,"latency":latency})
