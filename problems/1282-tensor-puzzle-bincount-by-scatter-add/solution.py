import numpy as np

def bincount(a: np.ndarray, n_bins: int) -> np.ndarray:
    """Count occurrences of 0..n_bins-1 in integer array a."""
    # Your code here
    return np.sum(np.expand_dims(np.arange(n_bins),1) == a,axis=1)
