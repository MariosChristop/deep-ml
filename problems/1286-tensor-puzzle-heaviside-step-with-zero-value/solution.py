import torch

def heaviside(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """Heaviside step: 0 if a<0, b if a==0, 1 if a>0 (no torch.heaviside)."""
    # Your code here
    return torch.where(a<=0,0.,1.).to(torch.float64)+torch.where(a!=0,0.,b).to(torch.float64)
