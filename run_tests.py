"""
Grade your work.

    python run_tests.py             # grade your answers in starter_*.py
    python run_tests.py solutions   # grade the reference answers (all should pass)
    python run_tests.py pandas      # grade just one domain (numpy/pandas/stats/ml/algorithms)

For each problem you'll see PASS / FAIL / TODO. FAIL prints a short preview of
the expected vs. your result so you can see what's off. Fresh inputs are built
for every call, so mutating a DataFrame in place is safe.
"""

import sys
import math
import importlib

import numpy as np
import pandas as pd

import _data as D


# --------------------------------------------------------------------------- #
# Comparison                                                                    #
# --------------------------------------------------------------------------- #

def _num(x):
    return isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, bool)


def values_match(a, b, atol=1e-6, rtol=1e-6):
    # None
    if a is None or b is None:
        return a is None and b is None
    # bool (before numbers, since bool is an int)
    if isinstance(a, bool) or isinstance(b, bool):
        return a == b
    # DataFrame
    if isinstance(a, pd.DataFrame) or isinstance(b, pd.DataFrame):
        if not (isinstance(a, pd.DataFrame) and isinstance(b, pd.DataFrame)):
            return False
        try:
            pd.testing.assert_frame_equal(
                a, b, check_dtype=False, check_exact=False,
                atol=atol, rtol=rtol, check_like=False,
            )
            return True
        except Exception:
            return False
    # Series
    if isinstance(a, pd.Series) or isinstance(b, pd.Series):
        if not (isinstance(a, pd.Series) and isinstance(b, pd.Series)):
            return False
        try:
            pd.testing.assert_series_equal(
                a, b, check_dtype=False, check_names=False,
                check_exact=False, atol=atol, rtol=rtol,
            )
            return True
        except Exception:
            return False
    # numpy array
    if isinstance(a, np.ndarray) or isinstance(b, np.ndarray):
        a = np.asarray(a)
        b = np.asarray(b)
        if a.shape != b.shape:
            return False
        if a.dtype.kind == "f" or b.dtype.kind == "f":
            return bool(np.allclose(a.astype(float), b.astype(float),
                                    atol=atol, rtol=rtol, equal_nan=True))
        return bool(np.array_equal(a, b))
    # dict
    if isinstance(a, dict) or isinstance(b, dict):
        if not (isinstance(a, dict) and isinstance(b, dict)):
            return False
        if set(a.keys()) != set(b.keys()):
            return False
        return all(values_match(a[k], b[k], atol, rtol) for k in a)
    # list / tuple
    if isinstance(a, (list, tuple)) or isinstance(b, (list, tuple)):
        if not (isinstance(a, (list, tuple)) and isinstance(b, (list, tuple))):
            return False
        if len(a) != len(b):
            return False
        return all(values_match(x, y, atol, rtol) for x, y in zip(a, b))
    # numbers
    if _num(a) and _num(b):
        return math.isclose(float(a), float(b), rel_tol=rtol, abs_tol=atol)
    # fallback
    return a == b


def preview(x, n=180):
    s = repr(x).replace("\n", " ")
    return s if len(s) <= n else s[:n] + " ..."


# --------------------------------------------------------------------------- #
# Test registry:  fn name  +  a callable that builds a fresh args tuple         #
# --------------------------------------------------------------------------- #

TESTS = {
    "numpy": [
        ("minmax_normalize", lambda: (np.array([2, 4, 6, 8]),)),
        ("minmax_normalize", lambda: (np.array([5, 5, 5]),)),          # all-equal edge
        ("top_k_indices",    lambda: (np.array([3, 1, 4, 1, 5, 9, 2, 6]), 3)),
        ("top_k_indices",    lambda: (np.array([1, 3, 3, 2]), 2)),      # tie -> lower index
        ("standardize",      lambda: (np.array([1, 2, 3, 4, 5]),)),
        ("pairwise_euclidean", lambda: (np.array([[0.0, 0.0], [3.0, 4.0]]),
                                        np.array([[0.0, 0.0], [6.0, 8.0]]))),
        ("row_normalize",    lambda: (np.array([[1.0, 1.0, 2.0],
                                                [0.0, 0.0, 0.0],
                                                [2.0, 2.0, 0.0]]),)),
        ("moving_average",   lambda: (np.array([1.0, 2.0, 3.0, 4.0, 5.0]), 3)),
        ("softmax",          lambda: (np.array([1.0, 2.0, 3.0]),)),
        ("softmax",          lambda: (np.array([1000.0, 1000.0, 999.0]),)),  # stability
        ("replace_nan_with_col_mean", lambda: (np.array([[1.0, np.nan],
                                                         [3.0, 4.0],
                                                         [np.nan, 8.0]]),)),
        ("iqr_outlier_mask", lambda: (np.array([1.0, 2.0, 3.0, 4.0, 100.0]),)),
        ("pct_returns",      lambda: (np.array([100.0, 110.0, 99.0]),)),
    ],
    "pandas": [
        ("avg_sales_by_region",       lambda: (D.sales_region_df(),)),
        ("add_revenue_and_filter",    lambda: (D.price_qty_df(),)),
        ("fill_missing_with_group_mean", lambda: (D.category_value_df(),)),
        ("top2_per_dept",             lambda: (D.dept_salary_df(),)),
        ("total_spent_per_customer",  lambda: D.orders_customers()),
        ("pivot_units",               lambda: (D.date_product_units(),)),
        ("rolling_mean_3",            lambda: (D.day_value_df(),)),
        ("count_by_two_keys",         lambda: (D.region_product_units(),)),
        ("bucket_ages",               lambda: (D.ages_df(),)),
        ("drop_dupes_keep_last",      lambda: (D.dupes_df(),)),
        ("rank_within_group",         lambda: (D.dept_salary_df(),)),
        ("share_of_group_total",      lambda: (D.region_product_units(),)),
        ("flag_customers_without_orders", lambda: D.orders_customers()),
        ("monthly_txn_summary",       lambda: (D.txns_df(),)),
        ("melt_wide_sales",           lambda: (D.wide_sales_df(),)),
        ("dept_salary_stats",         lambda: (D.dept_salary_df(),)),
    ],
    "stats": [
        ("mean_and_pop_std",          lambda: ([2, 4, 4, 4, 5, 5, 7, 9],)),
        ("bayes_posterior",           lambda: (0.005, 0.99, 0.95)),
        ("estimate_sum_prob",         lambda: (7, 200_000, 0)),          # tolerance
        ("pearson_corr",              lambda: ([1, 2, 3, 4], [2, 4, 6, 8])),
        ("pearson_corr",              lambda: ([1, 2, 3], [3, 2, 1])),
        ("zscores",                   lambda: ([1, 2, 3, 4, 5],)),
        ("confidence_interval_mean",  lambda: ([2, 4, 4, 4, 5, 5, 7, 9], 1.96)),
        ("bootstrap_se",              lambda: ([2, 4, 4, 4, 5, 5, 7, 9], 3000, 0)),  # tolerance
        ("covariance",                lambda: ([1, 2, 3, 4], [2, 4, 6, 8])),
        ("one_sample_t",              lambda: ([2, 4, 4, 4, 5, 5, 7, 9], 4.0)),
        ("binomial_pmf",              lambda: (2, 10, 0.1)),
        ("conversion_uplift",         lambda: (50, 1000, 65, 1000)),
        ("iqr_bounds",                lambda: ([1, 2, 3, 4, 100],)),
    ],
    "ml": [
        ("confusion_counts",          lambda: ([1, 0, 1, 1, 0, 0, 1, 0],
                                               [1, 0, 0, 1, 1, 0, 1, 0])),
        ("classification_metrics",    lambda: ([1, 0, 1, 1, 0, 0, 1, 0],
                                               [1, 0, 0, 1, 1, 0, 1, 0])),
        ("regression_metrics",        lambda: ([3, -0.5, 2, 7], [2.5, 0.0, 2, 8])),
        ("sigmoid",                   lambda: (np.array([-1.0, 0.0, 1.0]),)),
        ("sigmoid",                   lambda: (np.array([-50.0, 50.0]),)),   # stability
        ("binary_cross_entropy",      lambda: ([1, 0, 1], [0.9, 0.1, 0.8])),
        ("standardize_train_test",    lambda: (np.array([0.0, 10.0]),
                                               np.array([5.0, 20.0]))),
        ("train_test_split_idx",      lambda: (10, 0.3, 42)),
        ("kfold_indices",             lambda: (10, 3)),
        ("cosine_similarity",         lambda: (np.array([1.0, 0.0, 1.0]),
                                               np.array([0.0, 1.0, 1.0]))),
        ("one_hot",                   lambda: ([0, 2, 1, 2], 3)),
        ("gini_impurity",             lambda: ([1, 1, 0, 0],)),
        ("gini_impurity",             lambda: ([1, 1, 1],)),            # pure node
        ("entropy",                   lambda: ([1, 0],)),
        ("entropy",                   lambda: ([1, 1, 1, 1],)),          # pure node
        ("linreg_fit",                lambda: (np.array([[1.0], [2.0], [3.0]]),
                                               np.array([3.0, 5.0, 7.0]))),
        ("logistic_predict_proba",    lambda: (np.array([[1.0, 2.0], [0.0, 0.0]]),
                                               np.array([0.5, -0.25]), 0.1)),
        ("knn_predict",               lambda: (np.array([[0.0], [1.0], [2.0], [10.0]]),
                                               np.array([0, 0, 1, 1]),
                                               np.array([1.5]), 3)),
        ("mape",                      lambda: ([100.0, 200.0, 0.0],
                                               [110.0, 180.0, 5.0])),
    ],
    "algorithms": [
        ("two_sum",         lambda: ([2, 7, 11, 15], 9)),
        ("two_sum",         lambda: ([3, 2, 4], 6)),
        ("most_frequent",   lambda: ([1, 2, 2, 3, 3, 3, 3],)),
        ("most_frequent",   lambda: ([1, 1, 2, 2],)),               # tie -> smallest
        ("max_window_sum",  lambda: ([2, 1, 5, 1, 3, 2], 3)),
        ("max_subarray",    lambda: ([-2, 1, -3, 4, -1, 2, 1, -5, 4],)),
        ("is_anagram",      lambda: ("listen", "silent")),
        ("is_anagram",      lambda: ("rat", "car")),
        ("binary_search",   lambda: ([1, 3, 5, 7, 9], 7)),
        ("binary_search",   lambda: ([1, 3, 5], 4)),
        ("merge_intervals", lambda: ([[1, 3], [2, 6], [8, 10], [15, 18]],)),
        ("fib_dp",          lambda: (10,)),
        ("fib_dp",          lambda: (0,)),
        ("valid_parentheses",   lambda: ("([]{})",)),
        ("valid_parentheses",   lambda: ("(]",)),
        ("product_except_self", lambda: ([1, 2, 3, 4],)),
        ("move_zeros",          lambda: ([0, 1, 0, 3, 12],)),
        ("missing_number",      lambda: ([3, 0, 1],)),
        ("first_unique_char",   lambda: ("leetcode",)),
        ("first_unique_char",   lambda: ("aabb",)),               # none -> -1
        ("group_anagrams",      lambda: (["eat", "tea", "tan", "ate", "nat", "bat"],)),
        ("longest_consecutive", lambda: ([100, 4, 200, 1, 3, 2],)),
        ("climbing_stairs",     lambda: (5,)),
        ("min_coins",           lambda: ([1, 2, 5], 11)),
        ("min_coins",           lambda: ([2], 3)),                # impossible -> -1
        ("rotate_array",        lambda: ([1, 2, 3, 4, 5, 6, 7], 3)),
        ("top_k_frequent",      lambda: ([1, 1, 1, 2, 2, 3], 2)),
        ("top_k_frequent",      lambda: ([4, 4, 1, 1], 1)),       # tie -> smaller
        ("compress_string",     lambda: ("aabcccccaaa",)),
        ("compress_string",     lambda: ("abc",)),                # not shorter -> original
    ],
    "credit": [
        ("roc_auc",          lambda: ([1, 1, 1, 0, 1, 0, 0, 0],
                                      [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2])),
        ("ks_statistic",     lambda: ([1, 1, 1, 0, 1, 0, 0, 0],
                                      [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2])),
        ("gini_coefficient", lambda: ([1, 1, 1, 0, 1, 0, 0, 0],
                                      [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2])),
        ("lift_at_top_k",    lambda: ([1, 1, 1, 0, 1, 0, 0, 0],
                                      [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2], 0.25)),
        ("woe_iv",           lambda: (pd.DataFrame({
                                          "grade":   ["A", "A", "B", "B", "B", "C", "C", "A", "B", "C"],
                                          "default": [1, 0, 0, 0, 1, 1, 0, 0, 1, 0],
                                      }), "grade", "default")),
        ("threshold_metrics", lambda: ([1, 1, 1, 0, 1, 0, 0, 0],
                                       [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2], 0.55)),
        ("class_weights",    lambda: ([0, 0, 0, 1],)),
        ("psi",              lambda: ([100, 100, 100], [90, 100, 110])),
        ("expected_loss",    lambda: ([0.02, 0.10], [0.5, 0.4], [10_000, 5_000])),
        ("brier_score",      lambda: ([1, 0, 1, 0], [0.9, 0.2, 0.7, 0.4])),
        ("scorecard_score",  lambda: (0.04, 600, 50, 20)),
        ("capture_rate",     lambda: ([1, 1, 1, 0, 1, 0, 0, 0],
                                      [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2], 0.25)),
    ],
}

# Slightly looser tolerance for stochastic problems.
LOOSE = {"estimate_sum_prob": 0.02, "bootstrap_se": 0.05}


# --------------------------------------------------------------------------- #
# Runner                                                                        #
# --------------------------------------------------------------------------- #

GREEN, RED, GREY, BOLD, RESET = "\033[92m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"


def grade_domain(domain, which):
    sol = importlib.import_module(f"solutions_{domain}")
    stu = importlib.import_module(f"{which}_{domain}")

    n_pass = n_fail = n_todo = 0
    lines = []
    seen = {}

    for fn, make_args in TESTS[domain]:
        seen[fn] = seen.get(fn, 0) + 1
        label = fn if seen[fn] == 1 else f"{fn} (case {seen[fn]})"
        atol = LOOSE.get(fn, 1e-6)

        try:
            expected = getattr(sol, fn)(*make_args())
        except Exception as e:                       # bug in reference
            lines.append(f"  {RED}[REF-ERR]{RESET} {label}: {e}")
            n_fail += 1
            continue

        try:
            got = getattr(stu, fn)(*make_args())
        except NotImplementedError:
            lines.append(f"  {GREY}[TODO]{RESET} {label}")
            n_todo += 1
            continue
        except Exception as e:
            lines.append(f"  {RED}[ERROR]{RESET} {label}: {type(e).__name__}: {e}")
            n_fail += 1
            continue

        if values_match(expected, got, atol=atol, rtol=atol):
            lines.append(f"  {GREEN}[PASS]{RESET} {label}")
            n_pass += 1
        else:
            lines.append(f"  {RED}[FAIL]{RESET} {label}")
            lines.append(f"         expected: {preview(expected)}")
            lines.append(f"         got:      {preview(got)}")
            n_fail += 1

    total = n_pass + n_fail + n_todo
    header = f"{BOLD}{domain.upper():<12}{RESET} {n_pass}/{total} passed"
    if n_todo:
        header += f"  ({n_todo} to do)"
    if n_fail:
        header += f"  {RED}({n_fail} failing){RESET}"
    print(header)
    for ln in lines:
        print(ln)
    print()
    return n_pass, n_fail, n_todo


def main():
    args = [a for a in sys.argv[1:]]
    which = "starter"
    domains = list(TESTS.keys())

    for a in args:
        if a == "solutions":
            which = "solutions"
        elif a in TESTS:
            domains = [a]

    print(f"\nGrading: {which}_*  ({', '.join(domains)})\n" + "-" * 48)
    tp = tf = tt = 0
    for d in domains:
        p, f, t = grade_domain(d, which)
        tp += p; tf += f; tt += t

    print("=" * 48)
    msg = f"TOTAL  {tp} passed"
    if tt:
        msg += f", {tt} to do"
    if tf:
        msg += f", {tf} failing"
    print(f"{BOLD}{msg}{RESET}\n")


if __name__ == "__main__":
    main()
