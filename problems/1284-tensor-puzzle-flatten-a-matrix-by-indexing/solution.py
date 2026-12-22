import numpy as np

def flatten(A: np.ndarray) -> np.ndarray:
    """Row-major flatten of 2-D array A without reshape/ravel."""
    # Your code here
    r = np.arange(A.shape[0]*A.shape[1])
    return A[r//A.shape[1],r%A.shape[1]]
