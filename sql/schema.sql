-- Practice schema. Rebuilt fresh in memory every time you run sql_runner.py.

DROP TABLE IF EXISTS departments;
CREATE TABLE departments (id INTEGER PRIMARY KEY, name TEXT);
INSERT INTO departments VALUES (1, 'Engineering'), (2, 'Sales'), (3, 'Operations');

DROP TABLE IF EXISTS employees;
CREATE TABLE employees (id INTEGER PRIMARY KEY, name TEXT, salary INTEGER, dept_id INTEGER);
INSERT INTO employees VALUES
  (1, 'Ann', 120000, 1),
  (2, 'Bob', 150000, 1),
  (3, 'Cid',  90000, 1),
  (4, 'Dan',  80000, 2),
  (5, 'Eve', 110000, 2),
  (6, 'Fay',  70000, 3),
  (7, 'Gus',  70000, 3);   -- Fay and Gus tie for top of Operations

DROP TABLE IF EXISTS customers;
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT);
INSERT INTO customers VALUES (1, 'Alice'), (2, 'Bob'), (3, 'Cara'), (4, 'Drew');  -- Drew never orders

DROP TABLE IF EXISTS orders;
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, amount REAL, order_date TEXT);
INSERT INTO orders VALUES
  (10, 1,  50, '2024-01-05'),
  (11, 1,  25, '2024-01-09'),
  (12, 2, 300, '2024-01-06'),
  (13, 3,  80, '2024-01-07'),
  (14, 3,  20, '2024-02-01');

DROP TABLE IF EXISTS sales;
CREATE TABLE sales (sale_date TEXT, amount REAL);
INSERT INTO sales VALUES
  ('2024-01-01', 100), ('2024-01-01', 50),
  ('2024-01-02', 200),
  ('2024-01-03', 150);

DROP TABLE IF EXISTS logins;
CREATE TABLE logins (user_id INTEGER, login_date TEXT);
INSERT INTO logins VALUES
  (1, '2024-01-01'), (1, '2024-01-01'),   -- user 1 logs in twice on the 1st
  (2, '2024-01-02'), (2, '2024-01-02'),   -- user 2 logs in twice on the 2nd
  (1, '2024-01-03');

DROP TABLE IF EXISTS revenue;
CREATE TABLE revenue (month TEXT, amount REAL);
INSERT INTO revenue VALUES
  ('2024-01', 1000), ('2024-02', 1200), ('2024-03', 900), ('2024-04', 1080);
