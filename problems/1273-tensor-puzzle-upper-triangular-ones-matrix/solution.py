import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    i = np.expand_dims(np.arange(n),1)
    j = np.arange(n)
    return np.less_equal(i,j).astype(int)
