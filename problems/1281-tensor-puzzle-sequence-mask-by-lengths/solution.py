import torch

def sequence_mask(values: torch.Tensor, lengths: torch.Tensor) -> torch.Tensor:
    """Zero out positions at or beyond each row's length."""
    # Your code here
    arr = torch.concatenate([torch.arange(values.shape[1]).unsqueeze(0)]*values.shape[0], axis=0)
    mask = torch.less(arr, lengths.unsqueeze(1))
    return mask*values
