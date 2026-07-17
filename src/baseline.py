import numpy as np

def schedule(load):
    return np.clip(np.ceil(load/120),1,20).astype(int)
