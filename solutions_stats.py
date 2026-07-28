"""Reference solutions — stats & probability. Peek only after trying the starter."""

import numpy as np


def mean_and_pop_std(xs):
    x = np.asarray(xs, dtype=float)
    mu = x.mean()
    sd = np.sqrt(((x - mu) ** 2).mean())
    return (float(mu), float(sd))


def bayes_posterior(prevalence, sensitivity, specificity):
    p_d = prevalence
    p_nd = 1 - prevalence
    p_pos_d = sensitivity            # P(+ | disease)
    p_pos_nd = 1 - specificity       # P(+ | no disease)
    p_pos = p_pos_d * p_d + p_pos_nd * p_nd
    return float((p_pos_d * p_d) / p_pos)


def estimate_sum_prob(target, n_trials, seed):
    rng = np.random.default_rng(seed)
    rolls = rng.integers(1, 7, size=(n_trials, 2))
    return float(np.mean(rolls.sum(axis=1) == target))


def pearson_corr(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    xm = x - x.mean()
    ym = y - y.mean()
    denom = np.sqrt((xm ** 2).sum() * (ym ** 2).sum())
    if denom == 0:
        return 0.0
    return float((xm * ym).sum() / denom)


def zscores(xs):
    x = np.asarray(xs, dtype=float)
    sd = x.std()
    if sd == 0:
        return np.zeros_like(x)
    return (x - x.mean()) / sd


def confidence_interval_mean(xs, z):
    x = np.asarray(xs, dtype=float)
    n = len(x)
    se = x.std(ddof=1) / np.sqrt(n)   # sample std
    m = x.mean()
    return (float(m - z * se), float(m + z * se))


def bootstrap_se(xs, n_boot, seed):
    x = np.asarray(xs, dtype=float)
    rng = np.random.default_rng(seed)
    n = len(x)
    means = np.empty(n_boot)
    for i in range(n_boot):
        sample = rng.choice(x, size=n, replace=True)
        means[i] = sample.mean()
    return float(means.std(ddof=1))


def covariance(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    return float(((x - x.mean()) * (y - y.mean())).mean())


def one_sample_t(xs, mu0):
    x = np.asarray(xs, dtype=float)
    se = x.std(ddof=1) / np.sqrt(len(x))
    return float((x.mean() - mu0) / se)


def binomial_pmf(k, n, p):
    import math
    return float(math.comb(n, k) * p ** k * (1 - p) ** (n - k))


def conversion_uplift(conv_a, n_a, conv_b, n_b):
    rate_a = conv_a / n_a if n_a else 0.0
    rate_b = conv_b / n_b if n_b else 0.0
    abs_uplift = rate_b - rate_a
    rel_uplift = abs_uplift / rate_a if rate_a else 0.0
    return {"rate_a": float(rate_a), "rate_b": float(rate_b),
            "abs_uplift": float(abs_uplift), "rel_uplift": float(rel_uplift)}


def iqr_bounds(xs):
    x = np.asarray(xs, dtype=float)
    q1, q3 = np.percentile(x, [25, 75])
    iqr = q3 - q1
    return (float(q1 - 1.5 * iqr), float(q3 + 1.5 * iqr))
