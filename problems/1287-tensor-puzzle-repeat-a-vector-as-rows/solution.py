import torch

def repeat_rows(a: torch.Tensor, d: int) -> torch.Tensor:
    """Repeat vector a as d identical rows (no torch.repeat/tile)."""
    # Your code here
    return torch.cat([a.unsqueeze(0)]*d, 0)
