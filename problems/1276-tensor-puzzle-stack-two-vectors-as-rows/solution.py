import numpy as np

def vstack(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Stack 1-D arrays a and b as rows of a (2, n) matrix."""
    # Your code here
    res = np.zeros((2, a.shape[0]))
    res[0,:] = a
    res[1,:] = b
    return res
