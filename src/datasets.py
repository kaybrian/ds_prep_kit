"""Deterministic datasets for the pandas problems.

Every generator returns a FRESH object each call, so problems that add or
mutate columns never contaminate each other or the reference answers.
"""

import numpy as np
import pandas as pd


def sales_region_df():
    return pd.DataFrame({
        "region": ["North", "South", "North", "East", "South", "East", "North"],
        "sales":  [100, 200, 150, 300, 250, 120, 180],
    })


def price_qty_df():
    return pd.DataFrame({
        "item":     ["a", "b", "c", "d", "e"],
        "price":    [10, 500, 40, 250, 60],
        "quantity": [3, 3, 30, 5, 10],
    })


def category_value_df():
    return pd.DataFrame({
        "category": ["x", "x", "y", "y", "y", "z"],
        "value":    [10.0, np.nan, 20.0, 30.0, np.nan, 5.0],
    })


def dept_salary_df():
    return pd.DataFrame({
        "dept":     ["Eng", "Eng", "Eng", "Sales", "Sales", "Ops"],
        "employee": ["Ann", "Bob", "Cid", "Dan", "Eve", "Fay"],
        "salary":   [120, 150, 90, 80, 110, 70],
    })


def orders_customers():
    customers = pd.DataFrame({
        "customer_id": [1, 2, 3, 4],
        "name":        ["Alice", "Bob", "Cara", "Drew"],
    })
    orders = pd.DataFrame({
        "order_id":    [10, 11, 12, 13, 14],
        "customer_id": [1, 1, 2, 3, 3],
        "amount":      [50.0, 25.0, 300.0, 80.0, 20.0],
    })
    return orders, customers


def date_product_units():
    return pd.DataFrame({
        "date":    ["2024-01-01", "2024-01-01", "2024-01-02", "2024-01-02", "2024-01-03"],
        "product": ["A", "B", "A", "A", "B"],
        "units":   [5, 2, 3, 4, 6],
    })


def day_value_df():
    return pd.DataFrame({
        "day":   [1, 2, 3, 4, 5],
        "value": [10.0, 20.0, 30.0, 40.0, 50.0],
    })


def region_product_units():
    return pd.DataFrame({
        "region":  ["N", "N", "S", "S", "N"],
        "product": ["A", "B", "A", "A", "A"],
        "units":   [1, 2, 3, 4, 5],
    })


def ages_df():
    return pd.DataFrame({"age": [5, 17, 18, 30, 34, 35, 49, 50, 80]})


def dupes_df():
    return pd.DataFrame({
        "user_id": [1, 1, 2, 2, 3],
        "ts":      [100, 200, 50, 75, 10],
        "value":   ["a", "b", "c", "d", "e"],
    })


def txns_df():
    return pd.DataFrame({
        "txn_date": ["2024-01-05", "2024-01-20", "2024-02-03",
                     "2024-02-14", "2024-02-28", "2024-03-09"],
        "amount":   [120.0, 80.0, 200.0, 40.0, 60.0, 150.0],
    })


def wide_sales_df():
    return pd.DataFrame({
        "product": ["A", "B", "C"],
        "jan":     [10, 5, 8],
        "feb":     [12, 7, 6],
        "mar":     [9, 11, 14],
    })
