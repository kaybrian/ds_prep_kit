# Data Science Interview Prep Kit

Runnable, HackerRank-style practice for data-science interviews and coding
assessments. You write real functions and queries; a grader tells you
PASS / FAIL / TODO with expected-vs-yours on every miss. **113 problems:**
86 Python (numpy, pandas, statistics, ML, algorithms, credit risk) and 27 SQL
(15 general + 12 banking-flavored).

Built for anyone prepping a DS screen: analytics, ML engineering, product data
science, or fintech/banking roles. Every problem has a story-style statement
with a concrete example and the edge cases the grader checks — solutions are
graded on **results**, not function names.

## The web app (start here)

An interactive browser UI over the whole kit: problem list with
solved/attempted status, code editor, per-case PASS/FAIL with
expected-vs-yours diffs, SQL schema browser + scratch queries, and solution
reveal. Progress autosaves to `.progress.json`.

```bash
python3 -m venv .venv
.venv/bin/pip install numpy pandas streamlit streamlit-ace
.venv/bin/streamlit run app.py
```

Then open http://localhost:8501. (Don't run `python app.py` — Streamlit apps
must be started with `streamlit run`.)

## CLI setup (no web app needed)

Python 3 with **numpy** and **pandas**. SQL uses the standard-library
`sqlite3` (nothing to install). The ML and credit modules are pure
numpy/pandas on purpose — no sklearn — so you build the intuition from
scratch.

```bash
pip install numpy pandas
```

## The Python problems

Each domain has `starter_<domain>.py` (**you edit this**; every function
raises until you fill it in) and `solutions_<domain>.py` (reference; peek
after you try).

Domains: `numpy` (10), `pandas` (16), `stats` (12), `ml` (16),
`algorithms` (20), `credit` (12).

```bash
python run_tests.py             # grade everything in starter_*.py
python run_tests.py credit      # grade just one domain
python run_tests.py solutions   # run the reference answers (sanity check)
```

FAILs print expected-vs-yours. Fresh inputs are built for every check, so
mutating a DataFrame in place is fine.

### The credit-risk module

Aimed at banking/fintech-flavored interviews, but it's really **model
evaluation for imbalanced classifiers** — useful in any DS interview:
`roc_auc`, `ks_statistic`, `gini_coefficient`, `lift_at_top_k`, `woe_iv`
(Weight of Evidence + Information Value), `threshold_metrics`
(precision/recall/F1 at a cutoff), `class_weights` (imbalanced targets),
`psi` (drift monitoring), `expected_loss`, `brier_score` (calibration),
`scorecard_score`, and `capture_rate` (cumulative gains).

## The SQL problems

Two independent sandboxes under `sql/`, each with its own runner.

General (employees/customers/orders/sales) — window functions, joins,
GROUP BY/HAVING:

```bash
cd sql
python sql_runner.py schema          # see the tables
# read problems.md, write queries in my_queries.py, then:
python sql_runner.py                 # grade
python sql_runner.py answers         # expected results
python sql_runner.py "SELECT ..."    # scratch query
```

Banking (customers/accounts/transactions/loans) — the same SQL muscles on a
domain dataset: default rates by segment, RFM aggregates, running balances,
inactivity/churn, share-of-total via window:

```bash
cd sql
python banking_runner.py schema
# write queries in banking_queries.py, then:
python banking_runner.py             # grade
python banking_runner.py answers
```

## How interview topics map to modules

- **Classification & model evaluation** → ml module (confusion counts,
  precision/recall/F1, BCE, sigmoid) + credit module (AUC, KS, Gini,
  thresholds, calibration).
- **Ranking / targeting models** → `lift_at_top_k`, `capture_rate`.
- **Imbalanced data** → `class_weights`, `threshold_metrics`, operating points.
- **Model monitoring / drift** → `psi`.
- **Data wrangling / ETL** → the pandas module (groupby-transform, melt,
  dedupe-to-latest, pivots, named aggregation).
- **SQL screens** → both SQL sets; window functions carry the most points.
- **Stats foundations** → Bayes, confidence intervals, correlation,
  bootstrap, A/B uplift.
- **Coding screens** → the algorithms module (hash maps, sliding windows,
  Kadane, DP, binary search).

## A 2-day plan

**Day 1 — the point-carrying core.**
- `sql/` general (15) + banking (12). Nail window functions (RANK,
  DENSE_RANK, NTILE, LAG, running totals, moving averages, AVG/SUM OVER)
  and the domain framings (RFM, status pivots, MoM growth).
- `starter_pandas.py` — all 16.
- `starter_credit.py` — all 12, if your target role touches credit, churn,
  or any imbalanced-classification problem. Make AUC, KS, lift, and
  threshold tuning automatic.

**Day 2 — breadth and simulation.**
- `starter_numpy.py` (10), `starter_ml.py` (16), `starter_stats.py` (12),
  `starter_algorithms.py` (20). The ML metrics/split/scale pieces underpin
  everything; algorithms is the classic engineering screen.
- Redo anything you had to check the solution for — no peeking.
- **Time yourself**: pick ~6 mixed problems and give yourself a fixed clock.

Being able to *explain* your choices — why recall over precision for churn,
what a KS of 0.4 means, why you standardize with train-only statistics — is
what separates a pass from an offer. The statements teach those talking
points as you solve.

Night before: stop taking in new material and sleep. On the clock: skim every
question first, bank the easy ones, watch edge cases (empty input, ties,
NULLs, divide-by-zero, one-class inputs), and submit partials rather than
chasing perfect.
