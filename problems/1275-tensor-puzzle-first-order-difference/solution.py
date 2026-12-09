import torch

def diff(a: torch.Tensor) -> torch.Tensor:
    """First-order difference; out[0]=a[0], out[i]=a[i]-a[i-1] (no torch.diff)."""
    # Your code here
    M=torch.eye(a.shape[0]) + torch.diag(-1*torch.ones(a.shape[0]-1),-1)
    return M@a
