import numpy as np

def sequence_mask(values: np.ndarray, lengths: np.ndarray) -> np.ndarray:
    """Zero out positions j >= lengths[i] in each row i."""
    # Your code here
    arr = np.concatenate([np.expand_dims(np.arange(values.shape[1]),0)]*values.shape[0], axis=0)
    mask = np.less(arr, np.expand_dims(lengths, 1))
    return mask*values
