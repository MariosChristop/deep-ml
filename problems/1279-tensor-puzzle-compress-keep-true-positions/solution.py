import numpy as np

def compress(g: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Pack v[g] into the front of a zero vector of length len(v)."""
    # Your code here
    arr = np.array([v[i] if g[i] else 0 for i in range(v.shape[0])])
    order = np.argsort(arr == 0, kind="stable")
    return arr[order]
