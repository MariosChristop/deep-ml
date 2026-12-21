import numpy as np


def batched_matmul(A, B):
    """(b, n, m) times (b, m, p) -> (b, n, p), with one np.einsum call."""
    return np.einsum("bnm, bmp->bnp", A, B)


def attention_scores(Q, K):
    """(b, h, s, d) queries and (b, h, t, d) keys -> (b, h, s, t) dot products divided by sqrt(d)."""

    return (1/np.sqrt(np.array(Q).shape[3]))*np.einsum("bhsd,bhtd->bhst",np.array(Q),np.array(K))


def weighted_sum(X, w):
    """(b, s, d) vectors and (b, s) weights -> (b, d) weighted sums over the s axis."""
    return np.einsum("bsd,bs->bd",np.array(X),np.array(w))


def batched_outer(u, v):
    """(b, n) and (b, m) -> (b, n, m) outer products."""
    return np.einsum("bn,bm->bnm",np.array(u),np.array(v))


def head_traces(A):
    """(b, h, t, t) -> (b, h) traces."""
    return np.einsum("bhtt->bh",A)
