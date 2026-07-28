-- Reference SQL solutions. Try problems.md first; check here after.
-- (The grader in sql_runner.py uses these same queries internally.)

-- q1: second-highest distinct salary
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);

-- q2: highest-paid per department, keep ties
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

-- q3: customers with no orders
SELECT c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL
ORDER BY c.name;

-- q4: running total of daily revenue
SELECT sale_date,
       SUM(amount) AS daily_revenue,
       SUM(SUM(amount)) OVER (ORDER BY sale_date
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM sales
GROUP BY sale_date
ORDER BY sale_date;

-- q5: duplicate logins on the same day
SELECT user_id, login_date, COUNT(*) AS cnt
FROM logins
GROUP BY user_id, login_date
HAVING COUNT(*) > 1
ORDER BY user_id, login_date;

-- q6: month-over-month growth %
SELECT month,
       amount,
       ROUND(100.0 * (amount - LAG(amount) OVER (ORDER BY month))
             / LAG(amount) OVER (ORDER BY month), 2) AS mom_growth_pct
FROM revenue
ORDER BY month;

-- q7: department headcount + avg salary, HAVING >= 2
SELECT d.name AS department,
       COUNT(*) AS headcount,
       AVG(e.salary) AS avg_salary
FROM employees e
JOIN departments d ON d.id = e.dept_id
GROUP BY d.name
HAVING COUNT(*) >= 2
ORDER BY d.name;

-- q8: total spent per customer
SELECT c.name, SUM(o.amount) AS total
FROM customers c
JOIN orders o ON o.customer_id = c.id
GROUP BY c.name
ORDER BY total DESC, c.name;

-- q9: salary vs department average via window
SELECT e.name,
       e.salary,
       AVG(e.salary) OVER (PARTITION BY e.dept_id) AS dept_avg,
       e.salary - AVG(e.salary) OVER (PARTITION BY e.dept_id) AS diff
FROM employees e
ORDER BY e.name;

-- q10: top-2 salary ranks per department via DENSE_RANK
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
