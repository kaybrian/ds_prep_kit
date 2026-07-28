"""Reference solutions — numpy. Peek only after you've tried the starter."""

import numpy as np


def minmax_normalize(a):
    a = np.asarray(a, dtype=float)
    rng = a.max() - a.min()
    if rng == 0:
        return np.zeros_like(a)
    return (a - a.min()) / rng


def top_k_indices(a, k):
    a = np.asarray(a)
    order = np.argsort(-a, kind="stable")   # descending; ties keep lower index
    return [int(i) for i in order[:k]]


def standardize(a):
    a = np.asarray(a, dtype=float)
    sd = a.std()   # population std (ddof=0)
    if sd == 0:
        return np.zeros_like(a)
    return (a - a.mean()) / sd


def pairwise_euclidean(A, B):
    A = np.asarray(A, dtype=float)
    B = np.asarray(B, dtype=float)
    diff = A[:, None, :] - B[None, :, :]     # broadcast to (n, m, d)
    return np.sqrt((diff ** 2).sum(axis=2))


def row_normalize(M):
    M = np.asarray(M, dtype=float)
    sums = M.sum(axis=1, keepdims=True)
    return np.divide(M, sums, out=np.zeros_like(M), where=sums != 0)


def moving_average(a, w):
    a = np.asarray(a, dtype=float)
    return np.convolve(a, np.ones(w) / w, mode="valid")


def softmax(z):
    z = np.asarray(z, dtype=float)
    e = np.exp(z - z.max())
    return e / e.sum()


def replace_nan_with_col_mean(M):
    M = np.asarray(M, dtype=float).copy()
    col_means = np.nanmean(M, axis=0)
    rows, cols = np.where(np.isnan(M))
    M[rows, cols] = col_means[cols]
    return M


def iqr_outlier_mask(a):
    a = np.asarray(a, dtype=float)
    q1, q3 = np.percentile(a, [25, 75])
    iqr = q3 - q1
    return (a < q1 - 1.5 * iqr) | (a > q3 + 1.5 * iqr)


def pct_returns(prices):
    p = np.asarray(prices, dtype=float)
    return (p[1:] - p[:-1]) / p[:-1]
