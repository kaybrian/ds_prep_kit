"""
SQL practice sandbox (SQLite, in-memory, rebuilt every run).

    python sql_runner.py               grade your answers in my_queries.py
    python sql_runner.py schema        print every table and its rows
    python sql_runner.py answers       print the expected result of every question
    python sql_runner.py q3            print the expected result of one question
    python sql_runner.py "SELECT ..."  run any query of your own and see the result
    python sql_runner.py selftest      run the reference answers (sanity check)

Workflow: read problems.md, open my_queries.py, write each query, then run
`python sql_runner.py` to see PASS / FAIL / TODO. Grading compares the VALUES
of the rows (column aliases don't matter). Order only matters where the
question says "ORDER BY ...".
"""

import os
import sys
import sqlite3

HERE = os.path.dirname(os.path.abspath(__file__))

try:
    from my_queries import MY_QUERIES
except Exception:
    MY_QUERIES = {}

GREEN, RED, GREY, BOLD, RESET = "\033[92m", "\033[91m", "\033[90m", "\033[1m", "\033[0m"

PROMPTS = {
    "q1": "Second-highest DISTINCT salary in the company.",
    "q2": "Highest-paid employee(s) per department (keep ties).",
    "q3": "Customers who have never placed an order.",
    "q4": "Running total of daily revenue (sales), by date.",
    "q5": "Users who logged in more than once on the same day.",
    "q6": "Month-over-month revenue growth %, rounded to 2dp.",
    "q7": "Per department: headcount and avg salary, depts with >= 2 people.",
    "q8": "Total amount spent per customer (only those who ordered).",
    "q9": "Each employee's salary vs. their department average (window).",
    "q10": "Top 2 salaries per department by DENSE_RANK (keep ties).",
    "q11": "Split employees into salary quartiles with NTILE(4).",
    "q12": "Employees earning above the company-average salary.",
    "q13": "Each customer's LATEST order (ROW_NUMBER).",
    "q14": "3-day moving average of daily revenue (window frame).",
    "q15": "Per customer: first order, last order, and order count.",
}

# (query, order_sensitive) -- order_sensitive True where the prompt fixes an ORDER BY.
SOLUTIONS = {
    "q1": ("""
        SELECT MAX(salary) AS second_highest
        FROM employees
        WHERE salary < (SELECT MAX(salary) FROM employees);
    """, False),

    "q2": ("""
        WITH ranked AS (
            SELECT d.name AS department, e.name AS employee, e.salary,
                   RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rnk
            FROM employees e
            JOIN departments d ON d.id = e.dept_id
        )
        SELECT department, employee, salary
        FROM ranked
        WHERE rnk = 1
        ORDER BY department, employee;
    """, True),

    "q3": ("""
        SELECT c.name
        FROM customers c
        LEFT JOIN orders o ON o.customer_id = c.id
        WHERE o.id IS NULL
        ORDER BY c.name;
    """, True),

    "q4": ("""
        SELECT sale_date,
               SUM(amount) AS daily_revenue,
               SUM(SUM(amount)) OVER (ORDER BY sale_date
                   ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
        FROM sales
        GROUP BY sale_date
        ORDER BY sale_date;
    """, True),

    "q5": ("""
        SELECT user_id, login_date, COUNT(*) AS cnt
        FROM logins
        GROUP BY user_id, login_date
        HAVING COUNT(*) > 1
        ORDER BY user_id, login_date;
    """, True),

    "q6": ("""
        SELECT month,
               amount,
               ROUND(100.0 * (amount - LAG(amount) OVER (ORDER BY month))
                     / LAG(amount) OVER (ORDER BY month), 2) AS mom_growth_pct
        FROM revenue
        ORDER BY month;
    """, True),

    "q7": ("""
        SELECT d.name AS department,
               COUNT(*) AS headcount,
               AVG(e.salary) AS avg_salary
        FROM employees e
        JOIN departments d ON d.id = e.dept_id
        GROUP BY d.name
        HAVING COUNT(*) >= 2
        ORDER BY d.name;
    """, True),

    "q8": ("""
        SELECT c.name, SUM(o.amount) AS total
        FROM customers c
        JOIN orders o ON o.customer_id = c.id
        GROUP BY c.name
        ORDER BY total DESC, c.name;
    """, True),

    "q9": ("""
        SELECT e.name,
               e.salary,
               AVG(e.salary) OVER (PARTITION BY e.dept_id) AS dept_avg,
               e.salary - AVG(e.salary) OVER (PARTITION BY e.dept_id) AS diff
        FROM employees e
        ORDER BY e.name;
    """, True),

    "q10": ("""
        WITH ranked AS (
            SELECT d.name AS department, e.name AS employee, e.salary,
                   DENSE_RANK() OVER (PARTITION BY e.dept_id ORDER BY e.salary DESC) AS rnk
            FROM employees e
            JOIN departments d ON d.id = e.dept_id
        )
        SELECT department, employee, salary, rnk
        FROM ranked
        WHERE rnk <= 2
        ORDER BY department, rnk, employee;
    """, True),

    "q11": ("""
        SELECT name, salary,
               NTILE(4) OVER (ORDER BY salary DESC) AS quartile
        FROM employees
        ORDER BY salary DESC, name;
    """, True),

    "q12": ("""
        SELECT name, salary
        FROM employees
        WHERE salary > (SELECT AVG(salary) FROM employees)
        ORDER BY salary DESC, name;
    """, True),

    "q13": ("""
        WITH ranked AS (
            SELECT c.name, o.order_date, o.amount,
                   ROW_NUMBER() OVER (PARTITION BY o.customer_id
                                      ORDER BY o.order_date DESC) AS rn
            FROM orders o
            JOIN customers c ON c.id = o.customer_id
        )
        SELECT name, order_date, amount
        FROM ranked
        WHERE rn = 1
        ORDER BY name;
    """, True),

    "q14": ("""
        WITH daily AS (
            SELECT sale_date, SUM(amount) AS daily_revenue
            FROM sales
            GROUP BY sale_date
        )
        SELECT sale_date, daily_revenue,
               ROUND(AVG(daily_revenue) OVER (ORDER BY sale_date
                     ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS ma3
        FROM daily
        ORDER BY sale_date;
    """, True),

    "q15": ("""
        SELECT c.name,
               MIN(o.order_date) AS first_order,
               MAX(o.order_date) AS last_order,
               COUNT(*) AS n_orders
        FROM orders o
        JOIN customers c ON c.id = o.customer_id
        GROUP BY c.name
        ORDER BY c.name;
    """, True),
}

QIDS = list(SOLUTIONS.keys())


def build_db():
    conn = sqlite3.connect(":memory:")
    with open(os.path.join(HERE, "schema.sql")) as f:
        conn.executescript(f.read())
    return conn


def run(conn, sql):
    cur = conn.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    return cols, cur.fetchall()


def _norm(rows):
    out = []
    for r in rows:
        out.append(tuple(round(v, 6) if isinstance(v, float) else v for v in r))
    return out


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
    line = "  " + " | ".join(c.ljust(widths[i]) for i, c in enumerate(cols))
    sep = "  " + "-+-".join("-" * widths[i] for i in range(len(cols)))
    body = ["  " + " | ".join(cell.ljust(widths[i]) for i, cell in enumerate(r)) for r in disp]
    extra = [] if len(rows) <= limit else [f"  ... ({len(rows) - limit} more rows)"]
    return "\n".join([line, sep] + body + extra)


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
    """source: dict of qid -> query string (MY_QUERIES, or SOLUTIONS for selftest)."""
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
            gcols, grows = ecols, got
            print("    your result:")
            print(fmt(gcols, grows, limit=12))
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
        print(f"\nGrading your answers in my_queries.py\n" + "-" * 48)
        grade(conn, MY_QUERIES)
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
        # treat the argument as a raw SQL query
        try:
            cols, rows = run(conn, arg)
            print(fmt(cols, rows))
            print(f"\n  ({len(rows)} rows)\n")
        except Exception as e:
            print(f"{RED}SQL error:{RESET} {e}")


if __name__ == "__main__":
    main()
