import torch

def vstack(a: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """Stack two equal-length vectors as rows without torch.stack/vstack."""
    # Your code here
    A = torch.full((2, a.shape[0]), False)
    A[0,:] = True
    return A*a +(~A)*b
