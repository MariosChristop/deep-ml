import torch

def flip(a: torch.Tensor) -> torch.Tensor:
    """Reverse a vector via index arithmetic (no torch.flip)."""
    # Your code here
    return a[a.shape[0]-1-torch.arange(a.shape[0])]
