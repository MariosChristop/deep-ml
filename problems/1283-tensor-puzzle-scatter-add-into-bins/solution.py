import torch

def scatter_add(values: torch.Tensor, indices: torch.Tensor, n_bins: int) -> torch.Tensor:
    """Sum values into bins given by indices (no Tensor.scatter_add)."""
    # Your code here
    t = indices == torch.arange(n_bins).unsqueeze(1)
    return torch.sum(t*values,axis=1)
