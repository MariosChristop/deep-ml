import numpy as np

def scatter_add(values: np.ndarray, indices: np.ndarray, n_bins: int) -> np.ndarray:
    """Sum values into bins given by indices."""
    # Your code here
    t = indices == np.expand_dims(np.arange(n_bins),1)
    return np.sum(t*values,axis=1)