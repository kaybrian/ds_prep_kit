"""
STATS & PROBABILITY  --  fill in each function, then run:  python run_tests.py

The two simulation problems are graded with a tolerance, but to match closely
follow the exact random procedure described in the docstring.
"""

import numpy as np


def mean_and_pop_std(xs):
    """Return (mean, population_std) of a list of numbers, as a tuple of floats.

    Population std divides by n (ddof=0).
    """
    raise NotImplementedError


def bayes_posterior(prevalence, sensitivity, specificity):
    """Return P(disease | positive test) as a float.

    sensitivity = P(+ | disease); specificity = P(- | no disease);
    prevalence  = P(disease). Use Bayes' theorem, and remember the
    false-positive term P(+ | no disease) * P(no disease) in the denominator.
    """
    raise NotImplementedError


def estimate_sum_prob(target, n_trials, seed):
    """Monte-Carlo estimate of P(two fair dice sum to `target`), as a float.

    Procedure (follow exactly to match the reference):
      rng = np.random.default_rng(seed)
      rolls = rng.integers(1, 7, size=(n_trials, 2))
      return the fraction of trials whose two faces sum to `target`.
    """
    raise NotImplementedError


def pearson_corr(x, y):
    """Pearson correlation coefficient between equal-length x and y, from
    scratch (do NOT call np.corrcoef). Return a float; return 0.0 if either
    series has zero variance.
    """
    raise NotImplementedError


def zscores(xs):
    """Return the z-scores of xs as a float numpy array (population std).

    If std == 0, return zeros.
    """
    raise NotImplementedError


def confidence_interval_mean(xs, z):
    """Return (low, high): the z-based confidence interval for the MEAN.

    interval = mean +/- z * (sample_std / sqrt(n)), where sample_std uses
    ddof=1. Return a tuple of floats.
    """
    raise NotImplementedError


def bootstrap_se(xs, n_boot, seed):
    """Estimate the standard error of the mean by bootstrapping, as a float.

    Procedure (follow exactly to match the reference):
      rng = np.random.default_rng(seed)
      repeat n_boot times: draw a resample of size len(xs) with replacement
        via rng.choice(x, size=n, replace=True) and record its mean.
      return the std (ddof=1) of the collected bootstrap means.
    """
    raise NotImplementedError


def covariance(x, y):
    """POPULATION covariance between equal-length x and y, from scratch
    (divide by n, and don't call np.cov). Return a float.

    cov = mean( (x - x_mean) * (y - y_mean) )
    """
    raise NotImplementedError


def one_sample_t(xs, mu0):
    """One-sample t statistic testing mean(xs) against mu0, as a float.

    t = (sample_mean - mu0) / (sample_std / sqrt(n)), sample_std uses ddof=1.
    This is the 'is our average balance different from last year?' test.
    """
    raise NotImplementedError


def binomial_pmf(k, n, p):
    """P(X = k) for X ~ Binomial(n, p), from scratch, as a float.

    C(n, k) * p^k * (1-p)^(n-k). math.comb is allowed. e.g. the probability
    that exactly k of n loans default if each defaults independently w.p. p.
    """
    raise NotImplementedError


def conversion_uplift(conv_a, n_a, conv_b, n_b):
    """A/B campaign readout. Group A is control, B is treatment; conv_* are
    converter counts and n_* group sizes. Return a dict of floats:
        {"rate_a", "rate_b", "abs_uplift", "rel_uplift"}
    where abs_uplift = rate_b - rate_a and rel_uplift = abs_uplift / rate_a.
    Guard divisions: any denominator of 0 makes that value 0.0.
    """
    raise NotImplementedError


def iqr_bounds(xs):
    """Return (lower, upper) outlier fences by the 1.5*IQR rule, as floats.

    q1, q3 = 25th / 75th percentiles (np.percentile defaults);
    lower = q1 - 1.5*IQR, upper = q3 + 1.5*IQR.
    """
    raise NotImplementedError
