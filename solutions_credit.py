"""Reference solutions -- credit risk & customer analytics.

The metrics a bank actually scores models on: ROC-AUC, KS, Gini, WOE/IV, lift,
threshold tuning, class weights for imbalance, and population stability (PSI).
All pure numpy/pandas. Peek only after trying the starter.
"""

import numpy as np
import pandas as pd


def _average_ranks(a):
    """Ranks 1..n with ties assigned their average rank."""
    a = np.asarray(a, dtype=float)
    n = len(a)
    order = np.argsort(a, kind="mergesort")
    sorted_a = a[order]
    pos = np.arange(1, n + 1, dtype=float)
    r = np.empty(n, dtype=float)
    j = 0
    while j < n:
        k = j
        while k + 1 < n and sorted_a[k + 1] == sorted_a[j]:
            k += 1
        r[j:k + 1] = pos[j:k + 1].mean()
        j = k + 1
    ranks = np.empty(n, dtype=float)
    ranks[order] = r
    return ranks


def roc_auc(y_true, scores):
    """Area under the ROC curve, via the rank statistic (Mann-Whitney U).

    y_true is binary 0/1; higher score = more likely positive. Equivalent to
    P(score of a random positive > score of a random negative), ties = 0.5.
    Returns 0.5 if only one class is present.
    """
    y = np.asarray(y_true)
    s = np.asarray(scores, dtype=float)
    n_pos = int((y == 1).sum())
    n_neg = int((y == 0).sum())
    if n_pos == 0 or n_neg == 0:
        return 0.5
    ranks = _average_ranks(s)
    r_pos = ranks[y == 1].sum()
    auc = (r_pos - n_pos * (n_pos + 1) / 2) / (n_pos * n_neg)
    return float(auc)


def ks_statistic(y_true, scores):
    """Kolmogorov-Smirnov statistic used in scorecards.

    Rank by score descending; return the max gap between the cumulative share
    of positives (bads) and the cumulative share of negatives (goods). 0..1.
    """
    y = np.asarray(y_true)
    s = np.asarray(scores, dtype=float)
    n_pos = int((y == 1).sum())
    n_neg = int((y == 0).sum())
    if n_pos == 0 or n_neg == 0:
        return 0.0
    order = np.argsort(-s, kind="mergesort")
    ys = y[order]
    cum_pos = np.cumsum(ys == 1) / n_pos
    cum_neg = np.cumsum(ys == 0) / n_neg
    return float(np.max(np.abs(cum_pos - cum_neg)))


def gini_coefficient(y_true, scores):
    """Gini = 2 * AUC - 1 (the 'accuracy ratio' banks quote for scorecards)."""
    return float(2 * roc_auc(y_true, scores) - 1)


def lift_at_top_k(y_true, scores, k_frac):
    """Lift in the top k_frac of the population ranked by score descending.

    lift = (positive rate among the top k_frac) / (overall positive rate).
    Used to judge propensity/response models. k = round(k_frac * n), min 1.
    """
    y = np.asarray(y_true)
    s = np.asarray(scores, dtype=float)
    n = len(y)
    k = max(1, int(round(k_frac * n)))
    order = np.argsort(-s, kind="mergesort")
    top_rate = y[order][:k].mean()
    base = y.mean()
    if base == 0:
        return 0.0
    return float(top_rate / base)


def woe_iv(df, feature, target):
    """Weight of Evidence per category and total Information Value.

    `target` is binary with 1 = event/"bad" (default, churn), 0 = "good".
    For each category:
        dist_good = goods_in_cat / total_goods
        dist_bad  = bads_in_cat  / total_bads
        WOE       = ln(dist_good / dist_bad)
        IV_part   = (dist_good - dist_bad) * WOE
    Returns (woe_dict, iv) where woe_dict maps category -> WOE and iv is the
    sum of IV_part over categories.
    """
    y = df[target].to_numpy()
    total_good = float((y == 0).sum())
    total_bad = float((y == 1).sum())
    woe = {}
    iv = 0.0
    for cat in sorted(df[feature].unique()):
        mask = df[feature] == cat
        good = float(((y == 0) & mask.to_numpy()).sum())
        bad = float(((y == 1) & mask.to_numpy()).sum())
        dist_good = (good if good > 0 else 0.5) / total_good
        dist_bad = (bad if bad > 0 else 0.5) / total_bad
        w = float(np.log(dist_good / dist_bad))
        woe[cat] = w
        iv += (dist_good - dist_bad) * w
    return woe, float(iv)


def threshold_metrics(y_true, probs, threshold):
    """Classify probs at `threshold` (predict 1 if prob >= threshold), then
    return {"precision", "recall", "f1", "accuracy"} as floats. Denominators
    guarded to 0.0. Used to pick an operating point for a churn model.
    """
    y = np.asarray(y_true)
    p = np.asarray(probs, dtype=float)
    pred = (p >= threshold).astype(int)
    tp = int(np.sum((y == 1) & (pred == 1)))
    tn = int(np.sum((y == 0) & (pred == 0)))
    fp = int(np.sum((y == 0) & (pred == 1)))
    fn = int(np.sum((y == 1) & (pred == 0)))
    total = tp + tn + fp + fn
    precision = tp / (tp + fp) if (tp + fp) else 0.0
    recall = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    accuracy = (tp + tn) / total if total else 0.0
    return {"precision": precision, "recall": recall, "f1": f1, "accuracy": accuracy}


def class_weights(y):
    """Balanced class weights for an imbalanced binary target (sklearn's
    'balanced' convention): weight[c] = n_samples / (n_classes * count[c]).
    Returns {0: w0, 1: w1} as floats.
    """
    y = np.asarray(y)
    n = len(y)
    n0 = int((y == 0).sum())
    n1 = int((y == 1).sum())
    return {0: float(n / (2 * n0)), 1: float(n / (2 * n1))}


def psi(expected_counts, actual_counts):
    """Population Stability Index between two already-binned distributions.

    Inputs are per-bin counts. PSI = sum( (a% - e%) * ln(a% / e%) ) over bins,
    using each bin's share of its total. Zero shares are floored to a tiny
    value to keep the log finite. (>0.25 usually signals a big shift.)
    """
    e = np.asarray(expected_counts, dtype=float)
    a = np.asarray(actual_counts, dtype=float)
    e_pct = e / e.sum()
    a_pct = a / a.sum()
    eps = 1e-6
    e_pct = np.clip(e_pct, eps, None)
    a_pct = np.clip(a_pct, eps, None)
    return float(np.sum((a_pct - e_pct) * np.log(a_pct / e_pct)))


def expected_loss(pd_, lgd, ead):
    """Portfolio expected loss: sum over loans of PD * LGD * EAD."""
    pd_ = np.asarray(pd_, dtype=float)
    lgd = np.asarray(lgd, dtype=float)
    ead = np.asarray(ead, dtype=float)
    return float(np.sum(pd_ * lgd * ead))


def brier_score(y_true, probs):
    """Mean squared error of predicted probabilities — calibration check."""
    y = np.asarray(y_true, dtype=float)
    p = np.asarray(probs, dtype=float)
    return float(np.mean((p - y) ** 2))


def scorecard_score(p_default, base_score, base_odds, pdo):
    """Points-to-double-the-odds scaling used to turn PDs into score points."""
    odds = (1 - p_default) / p_default
    factor = pdo / np.log(2)
    offset = base_score - factor * np.log(base_odds)
    return float(offset + factor * np.log(odds))


def capture_rate(y_true, scores, k_frac):
    """Share of all positives found in the top k_frac ranked by score."""
    y = np.asarray(y_true)
    s = np.asarray(scores, dtype=float)
    total_pos = int((y == 1).sum())
    if total_pos == 0:
        return 0.0
    k = max(1, int(round(k_frac * len(y))))
    order = np.argsort(-s, kind="mergesort")
    return float((y[order][:k] == 1).sum() / total_pos)
