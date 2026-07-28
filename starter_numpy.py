"""
NUMPY  --  fill in each function, then run:  python run_tests.py

Rules of thumb the graders reward: vectorise (no Python loops over elements),
guard divide-by-zero, and return the exact type asked for.
"""

import numpy as np


def minmax_normalize(a):
    """Min-max scale a 1-D array into [0, 1].

    result[i] = (a[i] - min) / (max - min).
    If every value is equal (range == 0), return an all-zeros array of the
    same shape. Return a float numpy array.
    Example: [2, 4, 6, 8] -> [0.0, 0.333..., 0.667..., 1.0]
    """
    raise NotImplementedError


def top_k_indices(a, k):
    """Return the indices of the k largest values, ordered largest-first.

    Break ties by preferring the smaller index. Return a plain list of ints.
    Example: [3, 1, 4, 1, 5], k=2 -> [4, 2]   (values 5 then 4)
    """
    raise NotImplementedError


def standardize(a):
    """Z-score standardize a 1-D array to mean 0, unit variance.

    Use the POPULATION std (divide by n, i.e. ddof=0). If std == 0, return
    zeros. Return a float numpy array.
    """
    raise NotImplementedError


def pairwise_euclidean(A, B):
    """Euclidean distance between every row of A and every row of B.

    A has shape (n, d), B has shape (m, d). Return an (n, m) float array where
    result[i, j] is the distance between A[i] and B[j]. Use broadcasting, no
    explicit loops.
    """
    raise NotImplementedError


def row_normalize(M):
    """Divide each row of a 2-D array by its own sum.

    Rows that sum to 0 stay all zeros (no NaNs). Return a float numpy array.
    """
    raise NotImplementedError


def moving_average(a, w):
    """Moving average with window w over a 1-D array — VALID windows only,
    so the result has length len(a) - w + 1. Vectorise (np.convolve or
    cumsum trick), no Python loops. Return a float numpy array.
    Example: [1, 2, 3, 4, 5], w=3 -> [2.0, 3.0, 4.0]
    """
    raise NotImplementedError


def softmax(z):
    """Numerically stable softmax of a 1-D array.

    Subtract the max before exponentiating (otherwise exp overflows for
    large z). Result sums to 1. Return a float numpy array.
    """
    raise NotImplementedError


def replace_nan_with_col_mean(M):
    """Replace each NaN in a 2-D float array with the mean of the non-NaN
    values in its COLUMN (np.nanmean helps). Assume every column has at
    least one non-NaN value. Return a float numpy array.
    """
    raise NotImplementedError


def iqr_outlier_mask(a):
    """Boolean mask marking outliers by the 1.5*IQR rule.

    q1, q3 = 25th / 75th percentiles (np.percentile defaults); an outlier is
    < q1 - 1.5*IQR or > q3 + 1.5*IQR. Return a boolean numpy array.
    """
    raise NotImplementedError


def pct_returns(prices):
    """Simple percentage returns from a 1-D price series.

    result[i] = (prices[i+1] - prices[i]) / prices[i], so the result is one
    element shorter than the input. Return a float numpy array.
    Example: [100, 110, 99] -> [0.10, -0.10]
    """
    raise NotImplementedError
