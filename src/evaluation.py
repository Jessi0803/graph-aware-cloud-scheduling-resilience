import numpy as np

def evaluate(latency,resources):
    return {
        "resource_usage":float(np.mean(resources)),
        "high_latency_ratio":float(np.mean(latency>150))
    }
