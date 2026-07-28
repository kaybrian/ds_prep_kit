"""
Write your banking SQL here, then run:  python banking_runner.py

Read banking_problems.md for the full questions. See the data with:
    python banking_runner.py schema
Reference "today" for recency questions is 2024-04-01.
"""

BANKING_QUERIES = {
    # b1: Loan default rate (%) by segment.
    #     Columns: segment, n_loans, n_defaults, default_rate. ORDER BY segment.
    "b1": """

    """,

    # b2: Top 3 customers by total balance across all their accounts.
    #     Columns: name, total_balance. ORDER BY total_balance DESC, name. LIMIT 3.
    "b2": """

    """,

    # b3: Monthly transaction count and total value.
    #     Columns: month (YYYY-MM), n_txns, total_amount. ORDER BY month.
    "b3": """

    """,

    # b4: Running balance per account over time (credit adds, debit subtracts).
    #     Columns: account_id, txn_date, running_balance. ORDER BY account_id, txn_date.
    "b4": """

    """,

    # b5: Customers with NO transactions in the last 30 days (on/after 2024-03-02),
    #     across any of their accounts. Column: name. ORDER BY name.
    "b5": """

    """,

    # b6: Average account balance by segment, only segments with >= 2 customers.
    #     Columns: segment, n_customers, avg_balance. ORDER BY segment.
    "b6": """

    """,

    # b7: Each customer's total balance and their share (%) of the bank's total,
    #     using a window. Columns: name, total_balance, pct_of_bank.
    #     ORDER BY pct_of_bank DESC, name.
    "b7": """

    """,

    # b8: Month-over-month growth % of total transaction value (first month NULL,
    #     round 2dp). Columns: month, total_amount, mom_growth_pct. ORDER BY month.
    "b8": """

    """,

    # b9: Loan status mix per segment, pivoted with CASE.
    #     Columns: segment, n_current, n_default, n_paid. ORDER BY segment.
    "b9": """

    """,

    # b10: RFM per customer (txns joined through accounts), as of 2024-04-01:
    #      recency_days = whole days since their last transaction (julianday),
    #      frequency = txn count, monetary = total txn amount.
    #      Columns: name, recency_days, frequency, monetary. ORDER BY name.
    "b10": """

    """,

    # b11: Accounts that have never had a debit transaction (anti-join).
    #      Columns: account_id, name (owner). ORDER BY account_id.
    "b11": """

    """,

    # b12: Largest transaction per account with its date; keep ties (RANK).
    #      Columns: account_id, txn_date, amount. ORDER BY account_id.
    "b12": """

    """,
}
