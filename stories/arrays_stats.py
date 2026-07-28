# numpy + statistics statements. Markdown, keyed by (section, fn).

STATEMENTS = {

# --------------------------------------------------------------------------- #
# NUMPY                                                                        #
# --------------------------------------------------------------------------- #

("numpy", "minmax_normalize"): """
You're building features for a credit-scoring model. Account balances run from
pocket change to many millions — fed in raw, the huge values drown out
everything else. The classic fix is to squash every feature onto the same
0-to-1 scale first.

**Task.** Given a 1-D numpy array, min-max scale it:
`result[i] = (a[i] - min) / (max - min)`. Return a **float numpy array**.

**Example.**
```text
[2, 4, 6, 8]  ->  [0.0, 0.3333, 0.6667, 1.0]
```

**Watch out.**
- If every value is equal, the range is 0 — return **all zeros** of the same
  shape instead of dividing by zero.
- No Python loops; do it with array operations.
""",

("numpy", "top_k_indices"): """
Marketing wants to call the customers your propensity model is most excited
about. You have one score per customer; they want to know **which rows** hold
the k highest scores, best first.

**Task.** Return the indices of the k largest values, ordered largest-first,
as a **plain list of ints**.

**Example.**
```text
scores = [3, 1, 4, 1, 5],  k = 2
-> [4, 2]        # index 4 holds 5, index 2 holds 4
```

**Watch out.**
- On tied values, prefer the **smaller index** (a stable sort on the negated
  array does this for free).
- List of Python ints — not a numpy array.
""",

("numpy", "standardize"): """
Two features sit side by side: age (18–80) and monthly income (hundreds of
thousands). Any distance-based model will only "see" income. Z-scoring puts
every feature on the same footing: mean 0, spread 1.

**Task.** Z-score a 1-D array: `(a - mean) / std`, using the **population**
standard deviation (`ddof=0`, divide by n). Return a float numpy array.

**Example.**
```text
[1, 2, 3, 4, 5]  ->  [-1.414, -0.707, 0.0, 0.707, 1.414]
```

**Watch out.**
- If the std is 0 (all values identical), return **all zeros**.
""",

("numpy", "pairwise_euclidean"): """
You're segmenting customers. Every customer is a point in feature space, and
you need the distance from each of your n customers to each of m cluster
centres — an n × m grid of distances, computed all at once.

**Task.** A has shape (n, d), B has shape (m, d). Return an **(n, m) float
array** where `result[i, j]` is the Euclidean distance between row i of A and
row j of B. Use **broadcasting** — no explicit loops.

**Example.**
```text
A = [[0,0], [3,4]],  B = [[0,0], [6,8]]
-> [[ 0., 10.],
    [ 5.,  5.]]
```

**Hint.** `A[:, None, :] - B[None, :, :]` has shape (n, m, d); square, sum the
last axis, sqrt.
""",

("numpy", "row_normalize"): """
Each row of your matrix is one customer's spending split across categories
(groceries, fuel, school fees...). To compare customers you want **shares**,
not amounts — every row should sum to 1.

**Task.** Divide each row of a 2-D array by that row's sum. Return a float
numpy array.

**Example.**
```text
[[1, 1, 2],        [[0.25, 0.25, 0.5],
 [0, 0, 0],   ->    [0.  , 0.  , 0. ],
 [2, 2, 0]]         [0.5 , 0.5 , 0. ]]
```

**Watch out.**
- A customer with no spending (row sums to 0) must stay **all zeros** — no
  NaNs. `np.divide(..., out=..., where=...)` handles this cleanly.
""",

("numpy", "moving_average"): """
Daily branch transaction volumes are noisy — payday spikes, weekend dips. To
see the trend, ops asks for a smoothed series: the average of each window of w
consecutive days.

**Task.** Compute the moving average with window `w`, **valid windows only**,
so the output has length `len(a) - w + 1`. Vectorise it (`np.convolve` or the
cumsum trick). Return a float numpy array.

**Example.**
```text
[1, 2, 3, 4, 5],  w = 3  ->  [2.0, 3.0, 4.0]
# (1+2+3)/3, (2+3+4)/3, (3+4+5)/3
```

**Watch out.**
- No partial windows at the edges — the result is *shorter* than the input.
""",

("numpy", "softmax"): """
Your model scored one customer against three products: `[2.1, 0.3, 5.6]`.
The business wants those as probabilities that sum to 1 — "78% likely to take
the personal loan". That's softmax. The catch: `np.exp(1000)` overflows to
infinity, so the naive formula explodes on big scores.

**Task.** Compute the softmax of a 1-D array **stably**: subtract the max
before exponentiating, then `exp(z - max) / sum(exp(z - max))`. Return a float
numpy array (it should sum to 1).

**Example.**
```text
[1.0, 2.0, 3.0]  ->  [0.0900, 0.2447, 0.6652]
```

**Watch out.**
- Your code must survive `[1000.0, 1000.0, 999.0]` without overflow — that's
  exactly what the second test case checks.
""",

("numpy", "replace_nan_with_col_mean"): """
The data warehouse export has holes: some customers are missing income, others
missing age. Dropping those rows would throw away good data. A standard first
fix: fill each hole with the **column's** average.

**Task.** In a 2-D float array, replace every NaN with the mean of the
**non-NaN values in its column** (`np.nanmean` is your friend). Return a float
numpy array. Every column has at least one real value.

**Example.**
```text
[[1., nan],       [[1., 6.],
 [3., 4. ],  ->    [3., 4.],
 [nan, 8.]]        [2., 6.]]
# col 0 mean = (1+3)/2 = 2,  col 1 mean = (4+8)/2 = 6
```

**Watch out.**
- Don't mutate the input in place — work on a copy.
""",

("numpy", "iqr_outlier_mask"): """
A handful of transactions are 100x bigger than everything else — data-entry
errors or genuine whales, either way they'll wreck your averages. The box-plot
rule flags them: anything beyond 1.5 IQRs outside the middle 50% is suspect.

**Task.** Return a **boolean mask** marking outliers by the 1.5×IQR rule:
compute q1 and q3 (25th and 75th percentiles, `np.percentile` defaults), then
flag values `< q1 - 1.5*IQR` or `> q3 + 1.5*IQR`.

**Example.**
```text
[1, 2, 3, 4, 100]  ->  [False, False, False, False, True]
```

**Watch out.**
- Return booleans, not 0/1 ints, and keep the input's shape.
""",

("numpy", "pct_returns"): """
You track a portfolio's daily value. Risk reporting doesn't want the values —
it wants the day-to-day **percentage returns**: up 10%, down 10%.

**Task.** From a 1-D price series, compute simple returns:
`result[i] = (prices[i+1] - prices[i]) / prices[i]`. The output is **one
element shorter** than the input. Return a float numpy array.

**Example.**
```text
[100, 110, 99]  ->  [0.10, -0.10]
```

**Hint.** Slice, don't loop: `(p[1:] - p[:-1]) / p[:-1]`.
""",

# --------------------------------------------------------------------------- #
# STATISTICS                                                                   #
# --------------------------------------------------------------------------- #

("stats", "mean_and_pop_std"): """
Before any modelling, you profile a column: what's the typical value, and how
much does it wobble? Interviewers love making you compute these without
leaning on defaults — numpy and pandas disagree about std, and they want to
know you know why.

**Task.** Return `(mean, population_std)` of a list of numbers as a **tuple of
floats**. Population std divides by n (`ddof=0`).

**Example.**
```text
[2, 4, 4, 4, 5, 5, 7, 9]  ->  (5.0, 2.0)
```

**Watch out.**
- Plain Python floats in a tuple — not numpy scalars in an array.
""",

("stats", "bayes_posterior"): """
Your fraud model flags a transaction. The model catches 99% of fraud
(sensitivity) and clears 95% of legit payments (specificity) — but only 0.5%
of transactions are fraud. So: given the flag, what's the chance it's really
fraud? (Spoiler: far lower than 99% — that's the whole point of the question.)

**Task.** Return `P(disease | positive)` via Bayes' theorem, as a float:
```text
P(D|+) = P(+|D) * P(D) / [ P(+|D) * P(D)  +  P(+|no D) * P(no D) ]
```
where `P(+|no D) = 1 - specificity`.

**Example.**
```text
prevalence=0.005, sensitivity=0.99, specificity=0.95  ->  ~0.0904
# a positive flag is still only ~9% likely to be real fraud
```

**Watch out.**
- The false-positive term in the denominator is the part everyone forgets.
""",

("stats", "estimate_sum_prob"): """
Sometimes the fastest way to get a probability is to just simulate it a
million times — the Monte-Carlo approach behind credit-portfolio loss
simulations. Warm up on dice: what's the chance two fair dice sum to 7?

**Task.** Estimate `P(two dice sum to target)` by simulation. Follow this
procedure **exactly** so your answer matches the reference:
```python
rng = np.random.default_rng(seed)
rolls = rng.integers(1, 7, size=(n_trials, 2))
# return the fraction of rows whose two faces sum to `target`
```

**Example.**
```text
target=7, n_trials=200_000, seed=0  ->  ~0.1667  (true value 6/36)
```

**Watch out.**
- Graded with a tolerance, but only the exact procedure above lands inside it.
""",

("stats", "pearson_corr"): """
Does balance move with income? Correlation is the first number anyone asks
for — and the interviewer wants it **from scratch**, not `np.corrcoef`, to see
that you know what's inside.

**Task.** Compute the Pearson correlation between equal-length x and y:
centre both, then `sum(xc*yc) / sqrt(sum(xc^2) * sum(yc^2))`. Return a float.

**Example.**
```text
x=[1,2,3,4], y=[2,4,6,8]  ->  1.0     # perfectly in step
x=[1,2,3],   y=[3,2,1]    ->  -1.0    # perfectly opposed
```

**Watch out.**
- If either series has zero variance the formula divides by zero — return
  **0.0** instead.
""",

("stats", "zscores"): """
"How unusual is this customer?" A z-score answers in units everyone shares:
how many standard deviations from the mean. It's also the workhorse behind
simple anomaly flags.

**Task.** Return the z-scores of a list as a **float numpy array**, using the
population std (`ddof=0`).

**Example.**
```text
[1, 2, 3, 4, 5]  ->  [-1.414, -0.707, 0.0, 0.707, 1.414]
```

**Watch out.**
- All-identical input (std 0) returns all zeros.
""",

("stats", "confidence_interval_mean"): """
You sampled 8 branches and got an average wait time. Head office asks: "so
what's the range for the true average?" That's a confidence interval for the
mean.

**Task.** Return `(low, high)` where
`interval = mean ± z * sample_std / sqrt(n)` and the **sample** std uses
`ddof=1`. Return a tuple of floats.

**Example.**
```text
xs=[2,4,4,4,5,5,7,9], z=1.96  ->  (3.518, 6.482)
```

**Watch out.**
- `ddof=1` here (a *sample*), unlike the population-std problems above —
  mixing these up is the classic slip.
""",

("stats", "bootstrap_se"): """
Your sample is small and ugly-distributed, so the textbook formula for the
standard error feels shaky. The modern move: resample your own data thousands
of times and just *watch* how much the mean wobbles. That's the bootstrap.

**Task.** Estimate the standard error of the mean by bootstrapping. Follow
**exactly**:
```python
rng = np.random.default_rng(seed)
# n_boot times: resample len(xs) values WITH replacement via
#     rng.choice(x, size=n, replace=True)
# record each resample's mean; return std(means, ddof=1)
```

**Example.**
```text
xs=[2,4,4,4,5,5,7,9], n_boot=3000, seed=0  ->  ~0.66
```

**Watch out.**
- Graded with tolerance; the exact rng procedure keeps you inside it.
""",

("stats", "covariance"): """
Before correlation there's covariance: do balance and income move together at
all? It's the raw ingredient inside correlation, PCA, and portfolio risk.

**Task.** Compute the **population** covariance from scratch (no `np.cov`):
`mean( (x - x̄) * (y - ȳ) )`. Return a float.

**Example.**
```text
x=[1,2,3,4], y=[2,4,6,8]  ->  2.5
```

**Watch out.**
- Divide by n (population), not n-1 — `np.cov` defaults to n-1, which is why
  you're asked not to use it.
""",

("stats", "one_sample_t"): """
Last year the average customer balance was 4.0 (pick your favourite unit).
This year's sample of 8 customers averages higher. Real shift, or noise? The
one-sample t statistic is how you'd start answering.

**Task.** Compute `t = (sample_mean - mu0) / (sample_std / sqrt(n))` with the
sample std using `ddof=1`. Return a float.

**Example.**
```text
xs=[2,4,4,4,5,5,7,9], mu0=4.0  ->  ~1.32
```

**Watch out.**
- `ddof=1`. Again. It's always the ddof.
""",

("stats", "binomial_pmf"): """
You hold 10 small loans, each with a 10% chance of default, independent of
each other. Finance asks: what's the probability **exactly 2** default? That's
the binomial distribution — the backbone of simple portfolio-loss math.

**Task.** Compute `P(X = k)` for `X ~ Binomial(n, p)` from scratch:
`C(n, k) * p^k * (1-p)^(n-k)`. `math.comb` is allowed. Return a float.

**Example.**
```text
k=2, n=10, p=0.1  ->  0.1937
```

**Watch out.**
- It's *exactly* k, not "k or more".
""",

("stats", "conversion_uplift"): """
You A/B-tested a new loan-offer SMS. Control (A): 50 of 1000 converted.
Treatment (B): 65 of 1000. Marketing wants the readout in the language they
use: rates, absolute uplift, relative uplift.

**Task.** Return a dict of floats:
```text
{"rate_a", "rate_b", "abs_uplift", "rel_uplift"}
```
where `abs_uplift = rate_b - rate_a` and `rel_uplift = abs_uplift / rate_a`.

**Example.**
```text
(50, 1000, 65, 1000)
-> {"rate_a": 0.05, "rate_b": 0.065, "abs_uplift": 0.015, "rel_uplift": 0.3}
# "the new SMS lifted conversion 30%"
```

**Watch out.**
- Guard every division: a zero denominator makes that value **0.0**.
""",

("stats", "iqr_bounds"): """
Same box-plot logic as the numpy masking problem, but this time you're
publishing the **fences themselves** — the thresholds a data-quality job will
use to flag suspect transaction amounts from now on.

**Task.** Return `(lower, upper)` as floats, where
`lower = q1 - 1.5*IQR`, `upper = q3 + 1.5*IQR`, and q1/q3 are the 25th/75th
percentiles (`np.percentile` defaults).

**Example.**
```text
[1, 2, 3, 4, 100]  ->  (-1.0, 7.0)
# so 100 is (very) out of bounds
```

**Watch out.**
- Tuple of plain floats, `(lower, upper)` in that order.
""",
}
