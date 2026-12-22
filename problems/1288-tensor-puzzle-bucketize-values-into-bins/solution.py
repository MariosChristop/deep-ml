import torch

def bucketize(v: torch.Tensor, boundaries: torch.Tensor) -> torch.Tensor:
    """Bucket index = how many boundaries each value is >= (no torch.bucketize)."""
    # Your code here
    return torch.sum(torch.greater_equal(v.unsqueeze(1),boundaries),axis=1)
