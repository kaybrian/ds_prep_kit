# Prep Kit

Open source, runnable interview practice for **data science**,
**machine learning** and **software engineering**. You write real functions
and real queries; a grader tells you PASS / FAIL / TODO with the expected
result next to yours on every miss. 113 problems: 86 Python (numpy, pandas,
statistics, ML, algorithms, credit risk) and 27 SQL (15 general plus 12
banking flavored).

Pick a career track every time you start the app, and it curates the catalog
for you. Accounts, logins, career choice and progress are stored in a small
SQLite database, so several people can share one install and nobody loses
work.

MIT licensed. Contributions welcome, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Quick start

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run app.py
```

Open http://localhost:8501, create an account, pick a track. (Streamlit apps
must be started with `streamlit run`, not `python app.py`.)

## The tracks

| Track | What it covers |
| --- | --- |
| Data Science | numpy, pandas, statistics, both SQL sandboxes |
| Machine Learning | numpy, statistics, ML primitives, credit risk evaluation |
| Software Engineering | algorithms and data structures, general SQL |
| Everything | the full catalog |

The track picker comes up on every run. Your latest pick is saved as your
career preference and preselected next time; the sidebar lets you switch
mid-session.

## How grading works

Every problem has a story style statement with a concrete example and the
edge cases the grader checks. Python submissions are graded on **results**,
not function names: call your function whatever you like, the grader finds it
and compares outputs against the reference answers. SQL is graded on row
values, so your column aliases don't have to match. Fresh inputs are built
for every check, so mutating a DataFrame in place is safe.

## Practicing from the terminal

The web app is optional. Everything can be done with a text editor and
Python 3 with numpy and pandas installed. SQL uses the standard library
`sqlite3`, nothing extra to install. The ML and credit modules are pure
numpy and pandas on purpose, no sklearn, so you build the intuition from
scratch.

Each Python domain has `problems/starter_<domain>.py` (you edit this; every
function raises until you fill it in) and `problems/solutions_<domain>.py`
(reference answers, peek after you try).

```bash
python run_tests.py             # grade everything in problems/starter_*.py
python run_tests.py credit      # grade one domain
python run_tests.py solutions   # run the reference answers (sanity check)
```

The SQL problems live in two independent sandboxes under `sql/`, each with
its own runner:

```bash
cd sql
python sql_runner.py schema          # see the tables
# read problems.md, write queries in my_queries.py, then:
python sql_runner.py                 # grade
python sql_runner.py answers         # expected results
python sql_runner.py "SELECT ..."    # scratch query

python banking_runner.py schema      # same idea, banking dataset
# write queries in banking_queries.py, then:
python banking_runner.py
```

## Project layout

```
app.py             web app entry point
run_tests.py       terminal grader entry point
requirements.txt   numpy, pandas, streamlit, streamlit-ace
src/               application code
  engine.py        problem registry and grading engine
  grader.py        test registry and terminal runner
  auth.py          registration and login (PBKDF2, standard library)
  database.py      SQLite storage: users, career choice, progress
  tracks.py        career track definitions
  stories/         story style problem statements
problems/          starter files you edit, plus reference solutions
sql/               SQL sandboxes: schemas, prompts, runners, your queries
data/              created at runtime, holds prepkit.db (gitignored)
```

## The credit risk module

Aimed at banking and fintech interviews, but it's really **model evaluation
for imbalanced classifiers**, useful in any DS or ML interview: `roc_auc`,
`ks_statistic`, `gini_coefficient`, `lift_at_top_k`, `woe_iv` (Weight of
Evidence and Information Value), `threshold_metrics` (precision, recall, F1
at a cutoff), `class_weights`, `psi` (drift monitoring), `expected_loss`,
`brier_score` (calibration), `scorecard_score` and `capture_rate`.

## How interview topics map to modules

- **Classification and model evaluation**: the ml module (confusion counts,
  precision, recall, F1, BCE, sigmoid) plus the credit module (AUC, KS, Gini,
  thresholds, calibration).
- **Ranking and targeting models**: `lift_at_top_k`, `capture_rate`.
- **Imbalanced data**: `class_weights`, `threshold_metrics`, operating points.
- **Model monitoring and drift**: `psi`.
- **Data wrangling and ETL**: the pandas module (groupby transform, melt,
  dedupe to latest, pivots, named aggregation).
- **SQL screens**: both SQL sets; window functions carry the most points.
- **Stats foundations**: Bayes, confidence intervals, correlation, bootstrap,
  A/B uplift.
- **Coding screens**: the algorithms module (hash maps, sliding windows,
  Kadane, DP, binary search).

## A 2 day plan

**Day 1: the point-carrying core.**
- `sql/` general (15) plus banking (12). Nail window functions (RANK,
  DENSE_RANK, NTILE, LAG, running totals, moving averages) and the domain
  framings (RFM, status pivots, MoM growth).
- All 16 pandas problems.
- All 12 credit problems if your target role touches credit, churn or any
  imbalanced classification. Make AUC, KS, lift and threshold tuning
  automatic.

**Day 2: breadth and simulation.**
- numpy (10), ml (16), stats (12), algorithms (20). The ML metrics, split
  and scaling pieces underpin everything; algorithms is the classic
  engineering screen.
- Redo anything you had to check the solution for, no peeking this time.
- Time yourself: pick about 6 mixed problems and give yourself a fixed clock.

Being able to explain your choices (why recall over precision for churn,
what a KS of 0.4 means, why you standardize with train-only statistics) is
what separates a pass from an offer. The statements teach those talking
points as you solve.

The night before, stop taking in new material and sleep. On the clock, skim
every question first, bank the easy ones, watch the edge cases (empty input,
ties, NULLs, divide by zero, one-class inputs), and submit partials rather
than chasing perfect.

## License

MIT. See [LICENSE](LICENSE).
