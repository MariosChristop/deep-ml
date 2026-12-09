import torch

def roll(a: torch.Tensor) -> torch.Tensor:
    """Circular left-shift by one via index arithmetic (no torch.roll)."""
    # Your code here
    return torch.tensor([a[(i+1)%a.shape[0]] for i in range(a.shape[0])])
