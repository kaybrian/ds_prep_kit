# SQL problems

Edit your answers in `my_queries.py`, then run `python sql_runner.py` to grade.
See the data any time with `python sql_runner.py schema`.

## The tables

- **departments**(id, name)
- **employees**(id, name, salary, dept_id → departments.id)
- **customers**(id, name)
- **orders**(id, customer_id → customers.id, amount, order_date)
- **sales**(sale_date, amount) — multiple rows per day
- **logins**(user_id, login_date) — one row per login event
- **revenue**(month, amount) — one row per month

Grading compares row *values*, so your column aliases don't have to match.
Row order only matters where the problem says `ORDER BY`.

## Questions

**q1.** Return the second-highest *distinct* salary in the company as a single value.

**q2.** For each department, return the highest-paid employee(s). If two people tie
for the top salary, return both. Columns: `department, employee, salary`.
`ORDER BY department, employee`. *(window: `RANK()`)*

**q3.** Return the names of customers who have never placed an order.
Column: `name`. `ORDER BY name`. *(anti-join / `LEFT JOIN ... IS NULL`)*

**q4.** From `sales`, return each day's total revenue and the running (cumulative)
total up to and including that day. Columns: `sale_date, daily_revenue,
running_total`. `ORDER BY sale_date`. *(window aggregate over a `GROUP BY`)*

**q5.** Find users who logged in more than once on the same day.
Columns: `user_id, login_date, cnt`. `ORDER BY user_id, login_date`.
*(`GROUP BY ... HAVING COUNT(*) > 1`)*

**q6.** For `revenue`, compute month-over-month growth as a percentage, rounded to
2 decimals. The first month has no prior month, so its value is NULL.
Columns: `month, amount, mom_growth_pct`. `ORDER BY month`. *(window: `LAG()`)*

**q7.** Per department, return the headcount and average salary, but only for
departments with at least 2 employees. Columns: `department, headcount,
avg_salary`. `ORDER BY department`. *(join + `GROUP BY ... HAVING`)*

**q8.** Total amount spent per customer, for customers who placed at least one
order. Columns: `name, total`. `ORDER BY total DESC, name`.

**q9.** For every employee, show their salary, their department's average salary,
and the difference (salary − dept average), computed with a window function
(no self-join). Columns: `name, salary, dept_avg, diff`. `ORDER BY name`.
*(window aggregate: `AVG() OVER (PARTITION BY ...)`)*

**q10.** Using `DENSE_RANK()`, return the top 2 salary ranks per department (so ties
share a rank and both appear). Columns: `department, employee, salary, rnk`.
`ORDER BY department, rnk, employee`. *(window ranking + filter via CTE)*

**q11.** Assign every employee to a salary quartile: 1 = highest-paid group, 4 =
lowest. Columns: `name, salary, quartile`. `ORDER BY salary DESC, name`.
*(window: `NTILE(4) OVER (ORDER BY salary DESC)`)*

**q12.** Return the employees earning strictly more than the company-wide average
salary. Columns: `name, salary`. `ORDER BY salary DESC, name`.
*(scalar subquery in the WHERE clause)*

**q13.** For each customer who ordered, return their most recent order.
Columns: `name, order_date, amount`. `ORDER BY name`.
*(window: `ROW_NUMBER() OVER (PARTITION BY ... ORDER BY order_date DESC)` = 1
— the classic dedupe-to-latest pattern)*

**q14.** From `sales`, compute each day's total revenue and its 3-day moving
average (the current day and up to 2 previous days), rounded to 2 decimals.
Columns: `sale_date, daily_revenue, ma3`. `ORDER BY sale_date`.
*(window frame: `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW`)*

**q15.** Per customer who ordered: their first order date, last order date, and
number of orders. Columns: `name, first_order, last_order, n_orders`.
`ORDER BY name`. *(GROUP BY with MIN/MAX/COUNT)*
