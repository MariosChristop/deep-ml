import torch

def bincount(a: torch.Tensor, n_bins: int) -> torch.Tensor:
    """Count occurrences of each integer 0..n_bins-1 (no torch.bincount)."""
    # Your code here
    return  torch.sum(torch.arange(n_bins).unsqueeze(1) == a,axis=1)
