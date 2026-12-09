import numpy as np

def diff(a: np.ndarray) -> np.ndarray:
    """out[0]=a[0]; out[i]=a[i]-a[i-1] for i>0."""
    M=np.eye(a.shape[0]) + np.diag(-1*np.ones(a.shape[0]-1),-1)
    return M@a
