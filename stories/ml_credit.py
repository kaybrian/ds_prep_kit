# ML + credit-risk statements. Markdown, keyed by (section, fn).

STATEMENTS = {

# --------------------------------------------------------------------------- #
# MACHINE LEARNING                                                             #
# --------------------------------------------------------------------------- #

("ml", "confusion_counts"): """
Your churn model made its calls; reality came in a month later. Every
evaluation metric you'll ever quote starts from the same four numbers — count
them yourself once and precision/recall stop being abstract.

**Task.** Binary labels (0/1). Return
`{"tp": ..., "tn": ..., "fp": ..., "fn": ...}` as **int** counts.

**Example.**
```text
y_true=[1,0,1,1], y_pred=[1,0,0,1]  ->  {"tp":2, "tn":1, "fp":0, "fn":1}
```

**Watch out.**
- tp = predicted 1 AND actually 1; fp = predicted 1 but actually 0. Write the
  four conditions out — don't guess.
""",

("ml", "classification_metrics"): """
"The model is 94% accurate!" — on a dataset where 94% of customers don't
churn, that's what predicting *nobody churns* scores. This problem makes you
compute the numbers that actually matter, guarding every division.

**Task.** Binary labels. Return
`{"accuracy", "precision", "recall", "f1"}` as floats:
```text
precision = tp / (tp + fp)        "when we flag churn, how often are we right?"
recall    = tp / (tp + fn)        "of the real churners, how many did we catch?"
f1        = 2·p·r / (p + r)
```

**Example.**
```text
y_true=[1,0,1,1,0,0,1,0], y_pred=[1,0,0,1,1,0,1,0]
->  {"accuracy":0.75, "precision":0.75, "recall":0.75, "f1":0.75}
```

**Watch out.**
- Every denominator can be zero — return **0.0** for that metric, don't crash.
""",

("ml", "regression_metrics"): """
Your model forecasts monthly deposit inflows. Finance asks "how wrong is it,
in money?" (MAE), "does it punish big misses?" (RMSE), and "is it better than
just predicting the average?" (R²).

**Task.** Return `{"mae", "mse", "rmse", "r2"}` as floats, with
`r2 = 1 - SS_res / SS_tot` (SS_tot around the mean of y_true).

**Example.**
```text
y_true=[3, -0.5, 2, 7], y_pred=[2.5, 0.0, 2, 8]
->  {"mae":0.5, "mse":0.375, "rmse":0.612, "r2":0.949}
```

**Watch out.**
- If SS_tot is 0 (constant target), return `r2 = 0.0`.
""",

("ml", "sigmoid"): """
Logistic regression's output layer: squash any score into (0, 1). The naive
`1/(1+exp(-z))` overflows when z is a large negative number — and interviewers
know it.

**Task.** Numerically stable sigmoid, elementwise over an array. Return a
float numpy array.

**Example.**
```text
[-1, 0, 1]   ->  [0.269, 0.5, 0.731]
[-50, 50]    ->  [~0.0, ~1.0]        # must not overflow
```

**Hint.** Split by sign: for z >= 0 use `1/(1+exp(-z))`; for z < 0 use
`exp(z)/(1+exp(z))`. Both stay finite.
""",

("ml", "binary_cross_entropy"): """
The loss your churn model actually minimises. It rewards confident-and-right,
and *brutally* punishes confident-and-wrong — `log(0)` is negative infinity,
which is why the clip matters.

**Task.** Mean binary cross-entropy as a float:
`BCE = -mean( y*log(p) + (1-y)*log(1-p) )`, clipping p into
`[1e-12, 1 - 1e-12]` first.

**Example.**
```text
y=[1, 0, 1], p=[0.9, 0.1, 0.8]  ->  0.145
```

**Watch out.**
- Clip **before** the logs. A single p=0.0 or 1.0 without clipping is NaN.
""",

("ml", "standardize_train_test"): """
You scale features before training — but if the scaler ever *sees* the test
set, you've leaked the future into the model. Assessments test this constantly
because production incidents come from exactly this mistake.

**Task.** Compute mean and **population** std from `train` only; apply that
same transform to both train and test. Return
`(train_standardized, test_standardized)` as float arrays.

**Example.**
```text
train=[0, 10], test=[5, 20]
->  train -> [-1, 1],  test -> [0, 3]      # test uses TRAIN's mean=5, std=5
```

**Watch out.**
- If train std is 0, return zeros for **both** arrays.
""",

("ml", "train_test_split_idx"): """
Before sklearn there was a permutation and a slice. Reproduce the split
exactly — seeded, shuffled, then sorted — so the grader (and your future
self) gets identical folds every run.

**Task.** Return `(train_idx, test_idx)` as numpy arrays. Follow **exactly**:
```python
rng = np.random.default_rng(seed)
idx = rng.permutation(n)
n_test = round(n * test_frac)
test_idx  = sorted(idx[:n_test])
train_idx = sorted(idx[n_test:])
```

**Example.**
```text
n=10, test_frac=0.3, seed=42  ->  train has 7 indices, test has 3,
                                  disjoint, together covering 0..9
```
""",

("ml", "kfold_indices"): """
Five-fold cross-validation by hand: carve 0..n-1 into k contiguous test
blocks, everything else trains. The fiddly part — and the part being tested —
is what happens when n doesn't divide evenly.

**Task.** Return a list of k `(train_idx, test_idx)` tuples over 0..n-1,
**no shuffling**, contiguous folds. When n % k != 0, the **earlier** folds get
the extra element.

**Example.**
```text
n=10, k=3  ->  test sizes [4, 3, 3]
fold 1: test=[0..3]  train=[4..9]
fold 2: test=[4..6]  train=[0..3, 7..9]
fold 3: test=[7..9]  train=[0..6]
```
""",

("ml", "cosine_similarity"): """
Two customers, two spending vectors. Are they similar in *pattern*, ignoring
how much they spend in total? Cosine similarity is the metric behind
recommendation engines and embedding search.

**Task.** `dot(a, b) / (||a|| * ||b||)` for two 1-D vectors, as a float.

**Example.**
```text
a=[1, 0, 1], b=[0, 1, 1]  ->  0.5
```

**Watch out.**
- If either vector is all zeros, return **0.0** (not NaN).
""",

("ml", "one_hot"): """
Your model can't eat "segment = 2" as a number — segment 2 isn't "twice"
segment 1. One-hot encoding gives each class its own column.

**Task.** One-hot encode integer labels (0..n_classes-1) into an
`(len(labels), n_classes)` **int** array; row i has a single 1 in column
`labels[i]`.

**Example.**
```text
labels=[0, 2, 1, 2], n_classes=3
->  [[1,0,0],
     [0,0,1],
     [0,1,0],
     [0,0,1]]
```

**Hint.** Fancy indexing does it in one line:
`out[np.arange(len(labels)), labels] = 1`.
""",

("ml", "gini_impurity"): """
A decision tree is choosing where to split "defaulted vs didn't". It scores
each candidate split by how *mixed* the resulting nodes are — and Gini
impurity is that score.

**Task.** Gini impurity of a label list: `1 - sum(p_c²)` over classes, as a
float. 0 means the node is pure.

**Example.**
```text
[1, 1, 0, 0]  ->  0.5      # maximally mixed (binary)
[1, 1, 1]     ->  0.0      # pure
```

**Hint.** `np.unique(y, return_counts=True)`, shares, square, sum.
""",

("ml", "entropy"): """
The other node-impurity score — information theory's version. How many bits
of surprise are in this node's labels?

**Task.** Shannon entropy in **bits** (log base 2):
`-sum(p_c * log2(p_c))`, treating `0·log(0)` as 0. Return a float.

**Example.**
```text
[1, 0]        ->  1.0      # a fair coin: one full bit
[1, 1, 1, 1]  ->  0.0      # no surprise at all
```

**Watch out.**
- Only sum over classes that actually appear — that's how you avoid log(0).
""",

("ml", "linreg_fit"): """
Fit a linear regression with nothing but linear algebra — the normal
equation. This is "do you know what's inside `.fit()`?" as a question.

**Task.** X is (n, d), y is (n,). Prepend a column of ones (the intercept),
then solve the least-squares system `A w ≈ y` with `A = [1 | X]`
(`np.linalg.lstsq` or `solve` on the normal equations). Return w as a float
array of length d+1, **intercept first**.

**Example.**
```text
X=[[1],[2],[3]], y=[3, 5, 7]  ->  [1.0, 2.0]     # y = 1 + 2x, exactly
```

**Watch out.**
- Intercept **first** in the returned vector — the grader checks the order.
""",

("ml", "logistic_predict_proba"): """
The scorecard's coefficients are fitted and shipped; now score new customers.
Inference for logistic regression is one line of linear algebra plus the
sigmoid you already built.

**Task.** `p = sigmoid(X @ w + b)` where X is (n, d), w is (d,), b a scalar.
Return a float numpy array of length n. Keep the sigmoid stable.

**Example.**
```text
X=[[1,2],[0,0]], w=[0.5,-0.25], b=0.1
->  sigmoid([0.1, 0.1]) = [0.525, 0.525]
```
""",

("ml", "knn_predict"): """
The laziest classifier that works: to label a new customer, find the k most
similar existing customers and take a vote. No training step at all — the
question is really about distances, ordering, and deterministic tie-breaks.

**Task.** Predict x's label by majority vote of its k nearest training points
(Euclidean). Ties break **toward the smaller value** twice over: equal
distances → the lower index gets the spot; equal votes → the smaller label
wins. Return an int.

**Example.**
```text
X=[[0],[1],[2],[10]], y=[0,0,1,1], x=[1.5], k=3
distances: 1.5, 0.5, 0.5, 8.5 -> neighbours idx 1,2,0 -> labels 0,1,0 -> 0
```

**Hint.** `np.argsort(distances, kind="stable")[:k]` handles the distance
tie-break for free.
""",

("ml", "mape"): """
"The forecast is off by 12% on average" lands better in a business review
than any RMSE. But percentage errors explode when the actual value is zero —
so the spec tells you exactly what to do about it.

**Task.** Mean Absolute Percentage Error in **percent**:
`mean(|(t - p) / t|) * 100`, computed **only over entries where y_true != 0**.
If every target is zero, return 0.0.

**Example.**
```text
y_true=[100, 200, 0], y_pred=[110, 180, 5]
->  mean(0.10, 0.10) * 100 = 10.0      # the zero-target row is skipped
```
""",

# --------------------------------------------------------------------------- #
# CREDIT RISK                                                                  #
# --------------------------------------------------------------------------- #

("credit", "roc_auc"): """
The single number every credit-model review opens with. Your scorecard gives
each customer a risk score; AUC asks: *if I pick one random defaulter and one
random non-defaulter, how often does the defaulter score higher?* 0.5 = coin
flip, 1.0 = perfect ranking.

**Task.** Compute ROC-AUC from binary `y_true` and continuous `scores` using
the rank statistic (no threshold sweeping):
```text
AUC = (sum of ranks of positives - n_pos*(n_pos+1)/2) / (n_pos * n_neg)
```
with **average ranks for ties**. Return 0.5 if only one class is present.

**Example.**
```text
y=[1,1,1,0,1,0,0,0], scores=[.9,.8,.7,.6,.5,.4,.3,.2]  ->  0.9375
```

**Watch out.**
- The tie handling (average ranks) is the hard 20% — write a helper that
  ranks with ties averaged, or handle runs of equal scores explicitly.
""",

("credit", "ks_statistic"): """
The scorecard world's favourite: walk down the score-sorted list and watch two
running curves — % of all bads seen so far vs % of all goods seen so far. KS
is the widest gap between them: how cleanly the score separates the
populations. Banks quote it on every model: "KS of 0.4" is a strong retail
scorecard.

**Task.** Sort by score **descending**; track cumulative fraction of
positives and of negatives; return the max absolute gap as a float in 0..1.
Return 0.0 if only one class is present.

**Example.**
```text
y=[1,1,1,0,1,0,0,0], scores=[.9,.8,.7,.6,.5,.4,.3,.2]  ->  0.75
```
""",

("credit", "gini_coefficient"): """
Same information as AUC, different convention — model-validation teams and
regulators quote Gini (the "accuracy ratio"). The conversion is one line, and
knowing it *is* the question.

**Task.** `Gini = 2 * AUC - 1`. Return a float.

**Example.**
```text
AUC 0.9375  ->  Gini 0.875
```

**Hint.** Call your own `roc_auc` — you already did the hard part.
""",

("credit", "lift_at_top_k"): """
Marketing can only call 25% of the base. If they call the customers *your
propensity model* ranks highest, how many times more converters do they reach
than calling at random? That number — lift — is how response models get
judged.

**Task.** Rank by score descending, take the top `k = round(k_frac * n)` rows
(minimum 1). Return
`(positive rate in that top slice) / (overall positive rate)` as a float;
0.0 if the overall rate is 0.

**Example.**
```text
y=[1,1,1,0,1,0,0,0], scores=[.9,.8,.7,.6,.5,.4,.3,.2], k_frac=0.25
top 2 rows -> both positive -> rate 1.0;  overall rate 0.5  ->  lift 2.0
```
""",

("credit", "woe_iv"): """
The feature-engineering ritual of every traditional scorecard. For a
categorical feature (say, employment type), WOE measures how each category
tilts good-vs-bad; IV sums it into one "is this feature worth using?" number
(rule of thumb: IV > 0.3 = strong, < 0.02 = useless).

**Task.** `target` is binary, 1 = bad (default/churn). For each category of
`feature`:
```text
dist_good = goods_in_cat / total_goods
dist_bad  = bads_in_cat  / total_bads
WOE       = ln(dist_good / dist_bad)
IV_part   = (dist_good - dist_bad) * WOE
```
Return `(woe_dict, iv)` — category → WOE, and the summed IV. Every category
has at least one good and one bad.

**Example.**
```text
grades A,B,C with defaults -> {"A": 0.45, "B": -0.22, ...}, iv ≈ 0.08
```

**Watch out.**
- Goods are y==0, bads are y==1 — flipping them negates every WOE.
""",

("credit", "threshold_metrics"): """
The churn model outputs probabilities; the retention desk needs a yes/no list.
Where you cut decides everything: cut low and you flood the desk (precision
drops), cut high and churners slip through (recall drops). This function is
the operating-point picker.

**Task.** Predict 1 when `prob >= threshold`, then return
`{"precision", "recall", "f1", "accuracy"}` as floats, every denominator
guarded to 0.0.

**Example.**
```text
y=[1,1,1,0,1,0,0,0], probs=[.9,.8,.7,.6,.5,.4,.3,.2], threshold=0.55
-> predictions [1,1,1,1,0,0,0,0]
-> {"precision":0.75, "recall":0.75, "f1":0.75, "accuracy":0.75}
```

**Watch out.**
- `>=` at the threshold, not `>` — one boundary customer changes the numbers.
""",

("credit", "class_weights"): """
Only 4% of customers default, so a lazy model predicts "no default" for
everyone and looks 96% accurate. Class weights fix the incentive: make each
rare-class mistake cost proportionally more. This is sklearn's `"balanced"`
formula, computed by hand.

**Task.** `weight[c] = n_samples / (n_classes * count[c])` with n_classes=2.
Return `{0: w0, 1: w1}` as floats.

**Example.**
```text
y=[0, 0, 0, 1]  ->  {0: 0.667, 1: 2.0}
# the one defaulter counts 3x as much as each non-defaulter
```
""",

("credit", "psi"): """
Your scorecard was built on 2022 applicants. It's 2024 — are today's
applicants even the same population? PSI is the drift alarm every model
monitoring report runs on score bands (rule of thumb: < 0.1 fine, 0.1–0.25
watch, > 0.25 investigate).

**Task.** Both inputs are per-bin **counts**. Convert each to shares of its
own total, then
`PSI = sum( (a% - e%) * ln(a% / e%) )` across bins. Floor zero shares with a
tiny epsilon so the log stays finite. Return a float.

**Example.**
```text
expected=[100,100,100], actual=[90,100,110]  ->  ~0.0067    # stable
```
""",

("credit", "expected_loss"): """
The Basel trinity. For each loan: how likely is default (PD), how much of the
exposure is lost if it happens (LGD), and how much is at stake (EAD)?
Multiply, then sum across the book — that's the expected loss the bank
provisions for.

**Task.** Inputs are equal-length arrays (one entry per loan). Return
`sum(PD * LGD * EAD)` as a float.

**Example.**
```text
pd=[0.02, 0.10], lgd=[0.5, 0.4], ead=[10_000, 5_000]
->  0.02*0.5*10000 + 0.10*0.4*5000 = 100 + 200 = 300.0
```
""",

("credit", "brier_score"): """
AUC tells you the *ranking* is good; it says nothing about whether "20% PD"
actually means 20%. The Brier score checks calibration — mean squared distance
between predicted probabilities and what actually happened. Lower is better.

**Task.** `mean((prob - y)²)` as a float.

**Example.**
```text
y=[1,0,1,0], probs=[0.9, 0.2, 0.7, 0.4]
->  mean(0.01, 0.04, 0.09, 0.16) = 0.075
```

**Watch out.**
- It's `(p - y)²` with y as 0/1 numbers — no thresholding anywhere.
""",

("credit", "scorecard_score"): """
Customers don't see probabilities — they see "your score is 715". The bridge
is the points-to-double-the-odds (PDO) scaling every real scorecard uses:
anchor some score to some odds, and add `pdo` points every time the good:bad
odds double.

**Task.** Convert a default probability to score points, as a float:
```text
odds   = (1 - p) / p              # good:bad odds
factor = pdo / ln(2)
offset = base_score - factor * ln(base_odds)
score  = offset + factor * ln(odds)
```

**Example.**
```text
p_default=0.04, base_score=600, base_odds=50, pdo=20
odds = 24 -> score ≈ 578.9       # worse odds than 50:1, so below 600
```

**Watch out.**
- Odds are good:bad — `(1-p)/p`, not `p/(1-p)`. Flip it and high-risk
  customers get *better* scores.
""",

("credit", "capture_rate"): """
The collections team can review the riskiest 25% of accounts. The question
that decides budget: *what share of all the defaulters does that top slice
actually contain?* This is the cumulative-gains number — "the top 20% of
scores captures 60% of the bads".

**Task.** Rank by score descending, take the top `k = round(k_frac * n)` rows
(minimum 1). Return `(positives in top k) / (total positives)` as a float;
0.0 if there are no positives.

**Example.**
```text
y=[1,1,1,0,1,0,0,0], scores=[.9,.8,.7,.6,.5,.4,.3,.2], k_frac=0.25
top 2 rows hold 2 of the 4 bads  ->  0.5
```

**Watch out.**
- Related to lift but different: lift compares *rates*, capture compares
  *coverage of all positives*. Know both for the interview.
""",
}
