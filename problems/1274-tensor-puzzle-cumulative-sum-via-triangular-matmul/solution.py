import torch

def cumsum(a: torch.Tensor) -> torch.Tensor:
    """Prefix sums via lower-triangular matmul (no torch.cumsum)."""
    # Your code here
    a.to(dtype=torch.float32)
    n = a.shape[0]
    M_l_tr = torch.greater_equal(torch.arange(n).unsqueeze(1), torch.arange(n)).to(dtype=torch.float32)
    return torch.matmul(M_l_tr,a)
