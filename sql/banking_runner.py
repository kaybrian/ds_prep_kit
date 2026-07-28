"""
Banking SQL practice sandbox (SQLite, in-memory).  Reference "today" = 2024-04-01.

    python banking_runner.py               grade your answers in banking_queries.py
    python banking_runner.py schema        print every table and its rows
    python banking_runner.py answers       print the expected result of every question
    python banking_runner.py b3            print the expected result of one question
    python banking_runner.py "SELECT ..."  run any scratch query
    python banking_runner.py selftest      run the reference answers (sanity check)

Read banking_problems.md, write queries in banking_queries.py, then grade.
Grading compares row VALUES (aliases don't matter); order matters only where
the question says ORDER BY.
"""

import os
import sys
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))

try:
    from banking_queries import BANKING_QUERIES
except Exception:
    BANKING_QUERIES = {}

GREEN, RED, GREY, BOLD, RESET = "\033[92m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

PROMPTS = {
    "b1": "Loan default rate (%) by customer segment.",
    "b2": "Top 3 customers by total balance across accounts.",
    "b3": "Monthly transaction count and total value.",
    "b4": "Running balance per account over time (credit +, debit -).",
    "b5": "Customers with no transactions in the last 30 days (>= 2024-03-02).",
    "b6": "Avg account balance by segment, segments with >= 2 customers.",
    "b7": "Each customer's share (%) of the bank's total balance.",
    "b8": "Month-over-month growth % of total transaction value.",
    "b9": "Loan status mix per segment (pivot with CASE).",
    "b10": "RFM per customer: recency (days to 2024-04-01), frequency, monetary.",
    "b11": "Accounts that have never had a DEBIT transaction.",
    "b12": "Largest transaction per account, with its date (keep ties).",
}

SOLUTIONS = {
    "b1": ("""
        SELECT c.segment,
               COUNT(*) AS n_loans,
               SUM(CASE WHEN l.status = 'default' THEN 1 ELSE 0 END) AS n_defaults,
               ROUND(100.0 * SUM(CASE WHEN l.status = 'default' THEN 1 ELSE 0 END)
                     / COUNT(*), 2) AS default_rate
        FROM loans l
        JOIN customers c ON c.id = l.customer_id
        GROUP BY c.segment
        ORDER BY c.segment;
    """, True),

    "b2": ("""
        SELECT c.name, SUM(a.balance) AS total_balance
        FROM customers c
        JOIN accounts a ON a.customer_id = c.id
        GROUP BY c.name
        ORDER BY total_balance DESC, c.name
        LIMIT 3;
    """, True),

    "b3": ("""
        SELECT substr(txn_date, 1, 7) AS month,
               COUNT(*) AS n_txns,
               SUM(amount) AS total_amount
        FROM transactions
        GROUP BY substr(txn_date, 1, 7)
        ORDER BY month;
    """, True),

    "b4": ("""
        SELECT account_id,
               txn_date,
               SUM(CASE WHEN type = 'credit' THEN amount ELSE -amount END)
                   OVER (PARTITION BY account_id ORDER BY txn_date
                         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_balance
        FROM transactions
        ORDER BY account_id, txn_date;
    """, True),

    "b5": ("""
        SELECT name
        FROM customers
        WHERE id NOT IN (
            SELECT a.customer_id
            FROM accounts a
            JOIN transactions t ON t.account_id = a.id
            WHERE t.txn_date >= '2024-03-02'
        )
        ORDER BY name;
    """, True),

    "b6": ("""
        SELECT c.segment,
               COUNT(DISTINCT c.id) AS n_customers,
               ROUND(AVG(a.balance), 2) AS avg_balance
        FROM customers c
        JOIN accounts a ON a.customer_id = c.id
        GROUP BY c.segment
        HAVING COUNT(DISTINCT c.id) >= 2
        ORDER BY c.segment;
    """, True),

    "b7": ("""
        WITH cust_bal AS (
            SELECT customer_id, SUM(balance) AS total_balance
            FROM accounts
            GROUP BY customer_id
        )
        SELECT c.name,
               cb.total_balance,
               ROUND(100.0 * cb.total_balance / SUM(cb.total_balance) OVER (), 2) AS pct_of_bank
        FROM cust_bal cb
        JOIN customers c ON c.id = cb.customer_id
        ORDER BY pct_of_bank DESC, c.name;
    """, True),

    "b8": ("""
        WITH monthly AS (
            SELECT substr(txn_date, 1, 7) AS month,
                   SUM(amount) AS total_amount
            FROM transactions
            GROUP BY substr(txn_date, 1, 7)
        )
        SELECT month, total_amount,
               ROUND(100.0 * (total_amount - LAG(total_amount) OVER (ORDER BY month))
                     / LAG(total_amount) OVER (ORDER BY month), 2) AS mom_growth_pct
        FROM monthly
        ORDER BY month;
    """, True),

    "b9": ("""
        SELECT c.segment,
               SUM(CASE WHEN l.status = 'current' THEN 1 ELSE 0 END) AS n_current,
               SUM(CASE WHEN l.status = 'default' THEN 1 ELSE 0 END) AS n_default,
               SUM(CASE WHEN l.status = 'paid'    THEN 1 ELSE 0 END) AS n_paid
        FROM loans l
        JOIN customers c ON c.id = l.customer_id
        GROUP BY c.segment
        ORDER BY c.segment;
    """, True),

    "b10": ("""
        SELECT c.name,
               CAST(julianday('2024-04-01') - julianday(MAX(t.txn_date)) AS INTEGER)
                   AS recency_days,
               COUNT(*) AS frequency,
               SUM(t.amount) AS monetary
        FROM transactions t
        JOIN accounts a ON a.id = t.account_id
        JOIN customers c ON c.id = a.customer_id
        GROUP BY c.name
        ORDER BY c.name;
    """, True),

    "b11": ("""
        SELECT a.id AS account_id, c.name
        FROM accounts a
        JOIN customers c ON c.id = a.customer_id
        WHERE a.id NOT IN (
            SELECT account_id FROM transactions WHERE type = 'debit'
        )
        ORDER BY a.id;
    """, True),

    "b12": ("""
        WITH ranked AS (
            SELECT account_id, txn_date, amount,
                   RANK() OVER (PARTITION BY account_id
                                ORDER BY amount DESC) AS rnk
            FROM transactions
        )
        SELECT account_id, txn_date, amount
        FROM ranked
        WHERE rnk = 1
        ORDER BY account_id;
    """, True),
}

QIDS = list(SOLUTIONS.keys())


def build_db():
    conn = sqlite3.connect(":memory:")
    with open(os.path.join(HERE, "banking_schema.sql")) as f:
        conn.executescript(f.read())
    return conn


def run(conn, sql):
    cur = conn.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    return cols, cur.fetchall()


def _norm(rows):
    return [tuple(round(v, 6) if isinstance(v, float) else v for v in r) for r in rows]


def same(expected, got, order_sensitive):
    e, g = _norm(expected), _norm(got)
    if order_sensitive:
        return e == g
    return sorted(e, key=repr) == sorted(g, key=repr)


def fmt(cols, rows, limit=100):
    if not cols:
        return "  (no columns)"
    disp = [[("NULL" if v is None else str(v)) for v in r] for r in rows[:limit]]
    widths = [len(c) for c in cols]
    for r in disp:
        for i, cell in enumerate(r):
            widths[i] = max(widths[i], len(cell))
    header = "  " + " | ".join(c.ljust(widths[i]) for i, c in enumerate(cols))
    sep = "  " + "-+-".join("-" * widths[i] for i in range(len(cols)))
    body = ["  " + " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(r)) for r in disp]
    extra = [] if len(rows) <= limit else [f"  ... ({len(rows) - limit} more rows)"]
    return "\n".join([header, sep] + body + extra)


def show_tables(conn):
    names = [r[0] for r in conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
    for t in names:
        cols, rows = run(conn, f"SELECT * FROM {t}")
        print(f"\n{BOLD}{t}{RESET}  ({len(rows)} rows)")
        print(fmt(cols, rows))
    print()


def show_answer(conn, qid):
    sql, _ = SOLUTIONS[qid]
    cols, rows = run(conn, sql)
    print(f"\n{BOLD}{qid}{RESET}  {PROMPTS[qid]}")
    print(fmt(cols, rows))
    print()


def grade(conn, source):
    n_pass = n_fail = n_todo = 0
    for qid in QIDS:
        sol_sql, order_sensitive = SOLUTIONS[qid]
        _, expected = run(conn, sol_sql)
        my_sql = (source.get(qid) or "").strip()
        if not my_sql:
            print(f"  {GREY}[TODO]{RESET} {qid}  {PROMPTS[qid]}")
            n_todo += 1
            continue
        try:
            _, got = run(conn, my_sql)
        except Exception as e:
            print(f"  {RED}[ERROR]{RESET} {qid}  {type(e).__name__}: {e}")
            n_fail += 1
            continue
        if same(expected, got, order_sensitive):
            print(f"  {GREEN}[PASS]{RESET} {qid}  {PROMPTS[qid]}")
            n_pass += 1
        else:
            print(f"  {RED}[FAIL]{RESET} {qid}  {PROMPTS[qid]}")
            ecols, _ = run(conn, sol_sql)
            print(f"    expected ({'ordered' if order_sensitive else 'any order'}):")
            print(fmt(ecols, expected, limit=12))
            print("    your result:")
            print(fmt(ecols, got, limit=12))
            n_fail += 1
    print("\n" + "=" * 48)
    msg = f"TOTAL  {n_pass} passed"
    if n_todo:
        msg += f", {n_todo} to do"
    if n_fail:
        msg += f", {n_fail} failing"
    print(f"{BOLD}{msg}{RESET}\n")


def main():
    conn = build_db()
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg is None:
        print(f"\nGrading your answers in banking_queries.py\n" + "-" * 48)
        grade(conn, BANKING_QUERIES)
    elif arg == "schema":
        show_tables(conn)
    elif arg == "answers":
        for qid in QIDS:
            show_answer(conn, qid)
    elif arg == "selftest":
        print(f"\nSelf-test: running the reference answers\n" + "-" * 48)
        grade(conn, {q: SOLUTIONS[q][0] for q in QIDS})
    elif arg in SOLUTIONS:
        show_answer(conn, arg)
    else:
        try:
            cols, rows = run(conn, arg)
            print(fmt(cols, rows))
            print(f"\n  ({len(rows)} rows)\n")
        except Exception as e:
            print(f"{RED}SQL error:{RESET} {e}")


if __name__ == "__main__":
    main()
