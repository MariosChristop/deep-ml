import numpy as np

def bucketize(v: np.ndarray, boundaries: np.ndarray) -> np.ndarray:
    """Return bucket indices for v given sorted boundaries."""
    # Your code here
    return np.sum(np.greater_equal(np.expand_dims(v,1),boundaries),axis=1)
