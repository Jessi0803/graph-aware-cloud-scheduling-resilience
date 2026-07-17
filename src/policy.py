import numpy as np

def resilient_policy(latency,risk):
    return np.clip(np.ceil((latency+50*risk)/70),1,20).astype(int)
