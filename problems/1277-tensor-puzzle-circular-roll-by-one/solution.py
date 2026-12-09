import numpy as np

def roll(a: np.ndarray) -> np.ndarray:
    """Circular left shift by one."""
    # Your code here
    return  np.array([a[(i+1)%a.shape[0]] for i in range(a.shape[0])])
