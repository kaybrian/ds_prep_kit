-- Retail-banking practice schema. Rebuilt in memory each run of banking_runner.py.
-- Reference "today" for recency questions is 2024-04-01.

DROP TABLE IF EXISTS customers;
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, segment TEXT, join_date TEXT);
INSERT INTO customers VALUES
  (1, 'Alice', 'Premium', '2022-01-10'),
  (2, 'Bob',   'Retail',  '2023-03-05'),
  (3, 'Cara',  'Retail',  '2021-07-20'),
  (4, 'Drew',  'Premium', '2023-11-01'),
  (5, 'Ed',    'Retail',  '2020-05-15');

DROP TABLE IF EXISTS accounts;
CREATE TABLE accounts (id INTEGER PRIMARY KEY, customer_id INTEGER, balance REAL, open_date TEXT);
INSERT INTO accounts VALUES
  (101, 1,  5000, '2022-01-10'),
  (102, 1,  1500, '2022-06-01'),   -- Alice has two accounts
  (103, 2,   800, '2023-03-05'),
  (104, 3,  2000, '2021-07-20'),
  (105, 4, 10000, '2023-11-01'),
  (106, 5,   300, '2020-05-15');

DROP TABLE IF EXISTS transactions;
-- amount is always positive; direction is given by `type` ('credit' | 'debit').
CREATE TABLE transactions (id INTEGER PRIMARY KEY, account_id INTEGER,
                           txn_date TEXT, amount REAL, type TEXT);
INSERT INTO transactions VALUES
  (1,  101, '2024-01-05', 1000, 'credit'),
  (2,  101, '2024-02-10',  200, 'debit'),
  (3,  101, '2024-03-15',  500, 'credit'),
  (4,  103, '2024-01-20',  300, 'credit'),
  (5,  103, '2024-03-25',  100, 'debit'),
  (6,  104, '2024-02-01',  700, 'credit'),
  (7,  105, '2024-01-02', 5000, 'credit'),
  (8,  105, '2024-03-30', 1000, 'debit'),
  (9,  102, '2024-01-15',  400, 'credit'),
  (10, 106, '2024-01-10',   50, 'credit');

DROP TABLE IF EXISTS loans;
CREATE TABLE loans (id INTEGER PRIMARY KEY, customer_id INTEGER, principal REAL, status TEXT);
INSERT INTO loans VALUES
  (1001, 1, 20000, 'current'),
  (1002, 2,  5000, 'default'),
  (1003, 3,  3000, 'paid'),
  (1004, 3,  4000, 'default'),
  (1005, 4, 50000, 'current'),
  (1006, 5,  2000, 'default'),
  (1007, 2,  1000, 'current');
