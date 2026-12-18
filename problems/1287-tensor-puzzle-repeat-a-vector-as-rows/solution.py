import numpy as np

def repeat_rows(a: np.ndarray, d: int) -> np.ndarray:
    """Stack d copies of 1-D array a as rows."""
    # Your code here
    return np.concatenate([np.expand_dims(a,axis=0)]*d,axis=0)
