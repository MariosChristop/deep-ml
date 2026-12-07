import numpy as np

def cumsum(a: np.ndarray) -> np.ndarray:
    """Inclusive cumulative sum of 1-D array a without np.cumsum."""
    # Your code here
    n=a.shape[0]
    M_l_tr = np.greater_equal(np.expand_dims(np.arange(n),1), np.arange(n)).astype(float)
    return M_l_tr@a
