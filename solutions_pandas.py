"""Reference solutions — pandas. Peek only after you've tried the starter."""

import numpy as np
import pandas as pd


def avg_sales_by_region(df):
    return (df.groupby("region")["sales"].mean()
              .sort_values(ascending=False))


def add_revenue_and_filter(df):
    df = df.copy()
    df["revenue"] = df["price"] * df["quantity"]
    return df[df["revenue"] > 1000].reset_index(drop=True)


def fill_missing_with_group_mean(df):
    df = df.copy()
    df["value"] = (df.groupby("category")["value"]
                     .transform(lambda s: s.fillna(s.mean())))
    return df


def top2_per_dept(df):
    top = (df.sort_values("salary", ascending=False)
             .groupby("dept").head(2))
    return (top.sort_values(["dept", "salary"], ascending=[True, False])
               .reset_index(drop=True))


def total_spent_per_customer(orders, customers):
    merged = orders.merge(customers, on="customer_id", how="left")
    grouped = (merged.groupby("name")["amount"].sum()
                     .reset_index()
                     .rename(columns={"amount": "total"}))
    return (grouped.sort_values(["total", "name"], ascending=[False, True])
                   .reset_index(drop=True))


def pivot_units(df):
    p = df.pivot_table(index="date", columns="product",
                       values="units", aggfunc="sum", fill_value=0)
    return p.sort_index().sort_index(axis=1)


def rolling_mean_3(df):
    df = df.copy()
    df["rolling3"] = df["value"].rolling(window=3, min_periods=1).mean()
    return df


def count_by_two_keys(df):
    grouped = (df.groupby(["region", "product"])["units"].sum()
                 .reset_index())
    return grouped.sort_values(["region", "product"]).reset_index(drop=True)


def bucket_ages(df):
    df = df.copy()
    df["bucket"] = pd.cut(
        df["age"],
        bins=[0, 18, 35, 50, np.inf],
        right=False,
        labels=["0-17", "18-34", "35-49", "50+"],
    ).astype(str)
    return df


def drop_dupes_keep_last(df):
    out = (df.sort_values("ts")
             .drop_duplicates("user_id", keep="last"))
    return out.sort_values("user_id").reset_index(drop=True)


def rank_within_group(df):
    df = df.copy()
    df["rank"] = (df.groupby("dept")["salary"]
                    .rank(method="dense", ascending=False).astype(int))
    return (df.sort_values(["dept", "salary"], ascending=[True, False])
              .reset_index(drop=True))


def share_of_group_total(df):
    df = df.copy()
    df["share"] = df["units"] / df.groupby("region")["units"].transform("sum")
    return df


def flag_customers_without_orders(orders, customers):
    out = customers.copy()
    out["has_order"] = out["customer_id"].isin(orders["customer_id"])
    return (out[["name", "has_order"]]
            .sort_values("name").reset_index(drop=True))


def monthly_txn_summary(df):
    df = df.copy()
    df["month"] = df["txn_date"].str[:7]
    out = (df.groupby("month")
             .agg(total=("amount", "sum"), n_txns=("amount", "count"))
             .reset_index())
    return out.sort_values("month").reset_index(drop=True)


def melt_wide_sales(df):
    long = df.melt(id_vars="product", var_name="month", value_name="sales")
    return long.sort_values(["product", "month"]).reset_index(drop=True)


def dept_salary_stats(df):
    out = (df.groupby("dept")
             .agg(avg_salary=("salary", "mean"),
                  n_employees=("salary", "count"),
                  max_salary=("salary", "max"))
             .reset_index())
    return out.sort_values("dept").reset_index(drop=True)
