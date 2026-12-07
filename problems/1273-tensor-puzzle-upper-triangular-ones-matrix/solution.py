import torch

def triu_ones(n: int) -> torch.Tensor:
    """Upper-triangular ones matrix via comparisons (no torch.triu)."""
    # Your code here
    return torch.less_equal(torch.arange(n).unsqueeze(1), torch.arange(n)).to(dtype=torch.float64)
