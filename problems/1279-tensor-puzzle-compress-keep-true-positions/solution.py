import torch

def compress(g: torch.Tensor, v: torch.Tensor) -> torch.Tensor:
    """Keep values where g is True, packed left; pad right with zeros."""
    # Your code here
    arr = torch.tensor([v[i] if g[i] else 0 for i in range(v.shape[0])])
    ind = torch.argsort(arr==0,stable=True)
    return arr[ind]
