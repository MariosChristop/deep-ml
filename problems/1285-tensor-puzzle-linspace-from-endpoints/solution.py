import numpy as np

def linspace(start, stop, n: int) -> np.ndarray:
    """n evenly spaced values from start to stop inclusive."""
    # Your code here
    if n==1:
        return np.array(start)
    else:
        return start + np.arange(n)*((stop-start)/(n-1))