import numpy as np

def pad_to(a: np.ndarray, j: int) -> np.ndarray:
    """Pad a with zeros (or truncate) to length j."""
    # Your code here
    return np.array([a[i] if i < a.shape[0] else 0 for i in range(j)])
