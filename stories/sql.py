# SQL statements (general + banking sandboxes). Markdown, keyed by (set, qid).

STATEMENTS = {

# --------------------------------------------------------------------------- #
# GENERAL SANDBOX  (departments, employees, customers, orders, sales,          #
#                   logins, revenue)                                           #
# --------------------------------------------------------------------------- #

("sql_general", "q1"): """
Payroll wants a sanity check: what's the second-highest salary in the company —
counting **distinct** salary levels, so two people tied at the top still make
the next level down the answer?

**Task.** Return the second-highest *distinct* salary as a single value.

**Tables.** `employees(id, name, salary, dept_id)`

**Expected shape.**
```text
second_highest
120000
```

**Hint.** `MAX(salary)` below the overall max — or `DISTINCT` + `ORDER BY` +
`LIMIT 1 OFFSET 1`.
""",

("sql_general", "q2"): """
Each department head wants to know their top earner — and if two people tie at
the top, both must appear (which is exactly why `LIMIT 1` per group is wrong
and a window rank is right).

**Task.** For each department, the highest-paid employee(s), ties kept.
Columns: `department, employee, salary`. `ORDER BY department, employee`.

**Tables.** `employees(id, name, salary, dept_id)`, `departments(id, name)`

**Expected shape.**
```text
department   employee  salary
Engineering  Bob       150000
Operations   Fay       70000
Operations   Gus       70000    <- the tie, kept
Sales        Eve       110000
```

**Hint.** `RANK() OVER (PARTITION BY dept ORDER BY salary DESC)` then filter
rank = 1.
""",

("sql_general", "q3"): """
Marketing is building a win-back list: customers on the books who have
**never** placed an order.

**Task.** Names of customers with no orders. Column: `name`. `ORDER BY name`.

**Tables.** `customers(id, name)`, `orders(id, customer_id, amount, order_date)`

**Expected shape.**
```text
name
Drew
```

**Hint.** The anti-join pattern: `LEFT JOIN orders ... WHERE orders.id IS
NULL` (or `NOT IN` / `NOT EXISTS`).
""",

("sql_general", "q4"): """
The revenue dashboard shows each day's takings *and* the cumulative total for
the month so far. Daily totals need a GROUP BY; the running total needs a
window **on top of** that aggregate — the combination is the whole question.

**Task.** Per day: total revenue and running total up to and including that
day. Columns: `sale_date, daily_revenue, running_total`. `ORDER BY sale_date`.

**Tables.** `sales(sale_date, amount)` — multiple rows per day.

**Expected shape.**
```text
sale_date   daily_revenue  running_total
2024-01-01  150.0          150.0
2024-01-02  200.0          350.0
2024-01-03  150.0          500.0
```

**Hint.** `SUM(SUM(amount)) OVER (ORDER BY sale_date ROWS BETWEEN UNBOUNDED
PRECEDING AND CURRENT ROW)` — an aggregate inside a window is legal after
GROUP BY.
""",

("sql_general", "q5"): """
Security flagged odd behaviour: accounts logging in multiple times on the same
day. Find them.

**Task.** Users with more than one login on the same day.
Columns: `user_id, login_date, cnt`. `ORDER BY user_id, login_date`.

**Tables.** `logins(user_id, login_date)` — one row per login event.

**Expected shape.**
```text
user_id  login_date  cnt
1        2024-01-01  2
2        2024-01-02  2
```

**Hint.** `GROUP BY user_id, login_date HAVING COUNT(*) > 1` — this is *the*
HAVING question.
""",

("sql_general", "q6"): """
The board slide everyone recognises: monthly revenue with a
month-over-month growth column. The first month has nothing to compare to, so
it shows NULL — and the grader checks that.

**Task.** MoM revenue growth %, rounded to 2 decimals.
Columns: `month, amount, mom_growth_pct`. `ORDER BY month`.

**Tables.** `revenue(month, amount)` — one row per month.

**Expected shape.**
```text
month    amount  mom_growth_pct
2024-01  1000.0  NULL
2024-02  1200.0  20.0
2024-03  900.0   -25.0
2024-04  1080.0  20.0
```

**Hint.** `LAG(amount) OVER (ORDER BY month)` gives you last month on the
same row; then `ROUND(100.0 * (amount - prev) / prev, 2)`.
""",

("sql_general", "q7"): """
Org review: which departments are real teams (2+ people), and what do they
cost on average?

**Task.** Per department with **at least 2 employees**: headcount and average
salary. Columns: `department, headcount, avg_salary`. `ORDER BY department`.

**Tables.** `employees`, `departments`

**Expected shape.**
```text
department   headcount  avg_salary
Engineering  3          120000.0
Operations   2          70000.0
Sales        2          95000.0
```

**Hint.** Filter on the *aggregate* with HAVING — WHERE can't see COUNT(*).
""",

("sql_general", "q8"): """
The classic customer-value rollup: total spend per customer, biggest first —
only customers who actually ordered.

**Task.** Columns: `name, total`. `ORDER BY total DESC, name`.

**Tables.** `customers`, `orders`

**Expected shape.**
```text
name   total
Bob    300.0
Cara   100.0
Alice  75.0
```

**Hint.** Plain INNER JOIN + GROUP BY — the inner join is what drops
never-ordered customers.
""",

("sql_general", "q9"): """
Comp review: show each employee next to their department's average — without
a self-join. Window aggregates put group-level numbers on every row while
keeping all the rows.

**Task.** Per employee: salary, department average, and the difference.
Columns: `name, salary, dept_avg, diff`. `ORDER BY name`.

**Tables.** `employees`

**Expected shape.**
```text
name  salary  dept_avg  diff
Ann   120000  120000.0  0.0
Bob   150000  120000.0  30000.0
Cid   90000   120000.0  -30000.0
...
```

**Hint.** `AVG(salary) OVER (PARTITION BY dept_id)` — no GROUP BY anywhere.
""",

("sql_general", "q10"): """
Top-2 salary *levels* per department — and because it's DENSE_RANK, a tie
shares a rank and everyone at that level appears.

**Task.** Columns: `department, employee, salary, rnk` where rnk <= 2.
`ORDER BY department, rnk, employee`.

**Tables.** `employees`, `departments`

**Expected shape.**
```text
department   employee  salary  rnk
Engineering  Bob       150000  1
Engineering  Ann       120000  2
Operations   Fay       70000   1
Operations   Gus       70000   1    <- tied at rank 1
Sales        Eve       110000  1
Sales        Dan       80000   2
```

**Hint.** Rank in a CTE, filter outside it — you can't put a window function
in WHERE.
""",

("sql_general", "q11"): """
HR wants pay bands: split everyone into four equal-as-possible groups by
salary, 1 = the top quartile.

**Task.** Columns: `name, salary, quartile`. `ORDER BY salary DESC, name`.

**Tables.** `employees`

**Expected shape.**
```text
name  salary  quartile
Bob   150000  1
Ann   120000  1
Eve   110000  2
Cid   90000   2
Dan   80000   3
Fay   70000   4
Gus   70000   4
```

**Hint.** `NTILE(4) OVER (ORDER BY salary DESC)` — with 7 people the earlier
buckets get the extra members (2,2,2,1... note how SQLite deals them).
""",

("sql_general", "q12"): """
Who earns more than the company-wide average? One aggregate, used as a filter —
the scalar-subquery pattern.

**Task.** Employees with salary strictly above the overall average.
Columns: `name, salary`. `ORDER BY salary DESC, name`.

**Tables.** `employees`

**Expected shape.**
```text
name  salary
Bob   150000
Ann   120000
Eve   110000
```

**Hint.** `WHERE salary > (SELECT AVG(salary) FROM employees)`.
""",

("sql_general", "q13"): """
The CRM shows each customer's **most recent** order. Multiple orders per
customer, keep exactly one row each — the dedupe-to-latest pattern you'll use
weekly on real data.

**Task.** Each ordering customer's latest order.
Columns: `name, order_date, amount`. `ORDER BY name`.

**Tables.** `customers`, `orders`

**Expected shape.**
```text
name   order_date  amount
Alice  2024-01-09  25.0
Bob    2024-01-06  300.0
Cara   2024-02-01  20.0
```

**Hint.** `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date
DESC)` in a CTE, keep rn = 1.
""",

("sql_general", "q14"): """
Smooth the daily revenue line: each day's total plus the average of the last
3 days (today and up to two before). This is the window-**frame** question —
the `ROWS BETWEEN` clause is the point.

**Task.** Columns: `sale_date, daily_revenue, ma3` (rounded to 2dp).
`ORDER BY sale_date`.

**Tables.** `sales(sale_date, amount)` — aggregate to daily first.

**Expected shape.**
```text
sale_date   daily_revenue  ma3
2024-01-01  150.0          150.0
2024-01-02  200.0          175.0
2024-01-03  150.0          166.67
```

**Hint.** Daily totals in a CTE, then `AVG(daily_revenue) OVER (ORDER BY
sale_date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)`.
""",

("sql_general", "q15"): """
Customer lifecycle at a glance: when did they start, when were they last
seen, how many orders in between?

**Task.** Per ordering customer: first order date, last order date, order
count. Columns: `name, first_order, last_order, n_orders`. `ORDER BY name`.

**Tables.** `customers`, `orders`

**Expected shape.**
```text
name   first_order  last_order  n_orders
Alice  2024-01-05   2024-01-09  2
Bob    2024-01-06   2024-01-06  1
Cara   2024-01-07   2024-02-01  2
```

**Hint.** MIN, MAX and COUNT in one GROUP BY — dates in ISO format compare
correctly as text.
""",

# --------------------------------------------------------------------------- #
# BANKING SANDBOX  (customers, accounts, transactions, loans)                  #
# "today" = 2024-04-01                                                         #
# --------------------------------------------------------------------------- #

("sql_banking", "b1"): """
The risk committee's opening slide: default rate by customer segment. This is
the conditional-count pattern — counting a *subset* inside each group.

**Task.** Per segment: number of loans, number of defaults, and the default
rate as a % rounded to 2dp.
Columns: `segment, n_loans, n_defaults, default_rate`. `ORDER BY segment`.

**Tables.** `loans(id, customer_id, principal, status)`,
`customers(id, name, segment, join_date)`

**Expected shape.**
```text
segment  n_loans  n_defaults  default_rate
Premium  2        0           0.0
Retail   5        3           60.0
```

**Hint.** `SUM(CASE WHEN status = 'default' THEN 1 ELSE 0 END)` inside the
GROUP BY — the single most reusable SQL trick in banking analytics.
""",

("sql_banking", "b2"): """
Private banking wants its VIP shortlist: the 3 customers holding the most
money across **all** their accounts (some customers have several).

**Task.** Columns: `name, total_balance`. `ORDER BY total_balance DESC, name`,
top 3 only.

**Tables.** `customers`, `accounts(id, customer_id, balance, open_date)`

**Expected shape.**
```text
name   total_balance
Drew   10000.0
Alice  6500.0        <- two accounts, summed
Cara   2000.0
```

**Hint.** JOIN, GROUP BY customer, `LIMIT 3`.
""",

("sql_banking", "b3"): """
The monthly activity report: how many transactions and how much value moved,
per calendar month. The date column is a full `YYYY-MM-DD` string — you need
just the month part.

**Task.** Columns: `month ("YYYY-MM"), n_txns, total_amount`.
`ORDER BY month`.

**Tables.** `transactions(id, account_id, txn_date, amount, type)`

**Expected shape.**
```text
month    n_txns  total_amount
2024-01  5       6750.0
2024-02  2       900.0
2024-03  3       1600.0
```

**Hint.** `substr(txn_date, 1, 7)` — and GROUP BY the same expression.
""",

("sql_banking", "b4"): """
An account statement: every transaction with the balance *after* it. Credits
add, debits subtract — and the running sum restarts for each account. This is
the marquee window-function question in banking screens.

**Task.** Columns: `account_id, txn_date, running_balance`.
`ORDER BY account_id, txn_date`.

**Tables.** `transactions` (`amount` always positive; `type` is
'credit'/'debit')

**Expected shape.**
```text
account_id  txn_date    running_balance
101         2024-01-05  1000.0
101         2024-02-10  800.0     <- 1000 - 200 debit
101         2024-03-15  1300.0
102         2024-01-15  400.0     <- restarts per account
...
```

**Hint.** Sign the amount with CASE, then `SUM(...) OVER (PARTITION BY
account_id ORDER BY txn_date ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT
ROW)`.
""",

("sql_banking", "b5"): """
The churn early-warning list: customers with **no activity in the last 30
days** (nothing on/after 2024-03-02), across *any* of their accounts. Note
the join chain: customers → accounts → transactions.

**Task.** Column: `name`. `ORDER BY name`.

**Tables.** `customers`, `accounts`, `transactions`

**Expected shape.**
```text
name
Bob     <- wait, Bob transacted 2024-03-25... run it and see who's really quiet
Cara
Ed
```
(Don't trust the sketch — derive it. That's the exercise.)

**Hint.** Find customers who DID transact recently in a subquery, then
`NOT IN`.
""",

("sql_banking", "b6"): """
Product wants to compare segments by average account balance — but only
segments big enough to mean something (2+ customers).

**Task.** Columns: `segment, n_customers, avg_balance` (rounded 2dp).
`ORDER BY segment`. Only segments with >= 2 **distinct** customers.

**Tables.** `customers`, `accounts`

**Expected shape.**
```text
segment  n_customers  avg_balance
Premium  2            5500.0
Retail   3            1033.33
```

**Hint.** `COUNT(DISTINCT c.id)` — a customer with two accounts must count
once. That's the trap.
""",

("sql_banking", "b7"): """
Concentration risk: what share of the bank's total deposits does each customer
hold? Share-of-total via a window over the whole result — no second query, no
join back.

**Task.** Columns: `name, total_balance, pct_of_bank` (rounded 2dp).
`ORDER BY pct_of_bank DESC, name`.

**Tables.** `customers`, `accounts`

**Expected shape.**
```text
name   total_balance  pct_of_bank
Drew   10000.0        51.15
Alice  6500.0         33.25
Cara   2000.0         10.23
Bob    800.0          4.09
Ed     300.0          1.53
```

**Hint.** `SUM(total_balance) OVER ()` — an empty OVER() spans the whole
result set.
""",

("sql_banking", "b8"): """
Is transaction volume growing? Monthly totals with month-over-month growth % —
the same LAG pattern as the revenue question, now over an aggregated CTE.

**Task.** Columns: `month, total_amount, mom_growth_pct` (first month NULL,
rounded 2dp). `ORDER BY month`.

**Tables.** `transactions`

**Expected shape.**
```text
month    total_amount  mom_growth_pct
2024-01  6750.0        NULL
2024-02  900.0         -86.67
2024-03  1600.0        77.78
```

**Hint.** CTE with monthly sums first; LAG only sees rows that exist, so
aggregate before you lag.
""",

("sql_banking", "b9"): """
The lending book at a glance: per segment, how many loans are current, in
default, or paid off — as **columns**, not rows. Pivoting with CASE is how SQL
does it.

**Task.** Columns: `segment, n_current, n_default, n_paid`.
`ORDER BY segment`.

**Tables.** `loans`, `customers`

**Expected shape.**
```text
segment  n_current  n_default  n_paid
Premium  2          0          0
Retail   1          3          1
```

**Hint.** Three `SUM(CASE WHEN status = '...' THEN 1 ELSE 0 END)` columns in
one GROUP BY.
""",

("sql_banking", "b10"): """
The propensity-modelling feature set: RFM. As of **2024-04-01**, for every
customer who transacted: how recently (days since last transaction), how often
(count), how much (total amount)? These three columns feed half the
marketing models in retail banking.

**Task.** Columns: `name, recency_days, frequency, monetary`.
`ORDER BY name`. Note the join chain: transactions → accounts → customers.

**Tables.** `customers`, `accounts`, `transactions`

**Expected shape.**
```text
name   recency_days  frequency  monetary
Alice  17            4          2100.0
Bob    7             2          400.0
...
```

**Hint.** `CAST(julianday('2024-04-01') - julianday(MAX(txn_date)) AS
INTEGER)` for whole days.
""",

("sql_banking", "b11"): """
Dormancy screening: which accounts have **never** had a debit — money in,
never out? (Sleepy accounts are both an opportunity and a fraud flag.)

**Task.** Columns: `account_id, name` (the owner). `ORDER BY account_id`.

**Tables.** `accounts`, `customers`, `transactions`

**Expected shape.**
```text
account_id  name
102         Alice
104         Cara
106         Ed
```

**Hint.** Anti-join against only the debit rows:
`NOT IN (SELECT account_id FROM transactions WHERE type = 'debit')`.
""",

("sql_banking", "b12"): """
For each account: its single largest transaction and when it happened. If two
transactions tie for largest, keep both — which is why this is RANK, not
ROW_NUMBER (know the difference; interviewers ask it directly).

**Task.** Columns: `account_id, txn_date, amount`. `ORDER BY account_id`.

**Tables.** `transactions`

**Expected shape.**
```text
account_id  txn_date    amount
101         2024-01-05  1000.0
102         2024-01-15  400.0
103         2024-01-20  300.0
...
```

**Hint.** `RANK() OVER (PARTITION BY account_id ORDER BY amount DESC)` in a
CTE, keep rnk = 1.
""",
}
