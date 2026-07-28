"""
Write your SQL here, one query per question, then run:  python sql_runner.py

Read the full problem statements in problems.md. Leave a query as "" to skip
it (it'll show as TODO). See the data any time with: python sql_runner.py schema
"""

MY_QUERIES = {
    # q1: Second-highest DISTINCT salary in the company.
    "q1": """

    """,

    # q2: Highest-paid employee(s) per department. Columns: department, employee, salary.
    #     Keep ties. ORDER BY department, employee.
    "q2": """

    """,

    # q3: Customers who have never placed an order. Column: name. ORDER BY name.
    "q3": """

    """,

    # q4: Running total of daily revenue from `sales`.
    #     Columns: sale_date, daily_revenue, running_total. ORDER BY sale_date.
    "q4": """

    """,

    # q5: Users who logged in more than once on the same day.
    #     Columns: user_id, login_date, cnt. ORDER BY user_id, login_date.
    "q5": """

    """,

    # q6: Month-over-month revenue growth %, rounded to 2 decimals (first month is NULL).
    #     Columns: month, amount, mom_growth_pct. ORDER BY month.
    "q6": """

    """,

    # q7: Per department, headcount and average salary, only departments with >= 2 employees.
    #     Columns: department, headcount, avg_salary. ORDER BY department.
    "q7": """

    """,

    # q8: Total amount spent per customer (only customers who ordered).
    #     Columns: name, total. ORDER BY total DESC, name.
    "q8": """

    """,

    # q9: Each employee's salary, their department average, and the difference, via a window.
    #     Columns: name, salary, dept_avg, diff. ORDER BY name.
    "q9": """

    """,

    # q10: Top 2 salaries per department using DENSE_RANK (keep ties at the same rank).
    #      Columns: department, employee, salary, rnk. ORDER BY department, rnk, employee.
    "q10": """

    """,

    # q11: Salary quartiles with NTILE(4), 1 = highest-paid group.
    #      Columns: name, salary, quartile. ORDER BY salary DESC, name.
    "q11": """

    """,

    # q12: Employees earning strictly above the company-average salary.
    #      Columns: name, salary. ORDER BY salary DESC, name.
    "q12": """

    """,

    # q13: Each customer's latest order via ROW_NUMBER.
    #      Columns: name, order_date, amount. ORDER BY name.
    "q13": """

    """,

    # q14: Daily revenue and its 3-day moving average, rounded to 2dp.
    #      Columns: sale_date, daily_revenue, ma3. ORDER BY sale_date.
    "q14": """

    """,

    # q15: Per customer: first order, last order, order count.
    #      Columns: name, first_order, last_order, n_orders. ORDER BY name.
    "q15": """

    """,
}
