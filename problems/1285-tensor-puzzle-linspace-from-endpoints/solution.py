import torch

def linspace(start, stop, n: int) -> torch.Tensor:
    """n evenly spaced values from start to stop inclusive (no torch.linspace)."""
    # Your code here
    if n==1:
        return torch.tensor(start, dtype=torch.float64)
    else:
        res = start + torch.arange(n)*((stop-start)/(n-1))
        return  res.to(torch.float64)
