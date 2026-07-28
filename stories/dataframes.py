# pandas statements. Markdown, keyed by (section, fn).

STATEMENTS = {

("pandas", "avg_sales_by_region"): """
The regional manager wants one line per region — "who's selling, best first" —
from a raw transaction dump.

**Task.** `df` has columns `[region, sales]`. Return a pandas **Series**
indexed by region with the *mean* sales per region, sorted by value
**descending**.

**Example.**
```text
region  sales            East     210.0
North     100      ->    South    225.0   (sorted desc by mean)
South     200            North    143.3
...
```

**Watch out.**
- A Series, not a DataFrame — `groupby(...)["sales"].mean()` then sort.
""",

("pandas", "add_revenue_and_filter"): """
The products table has price and quantity but nobody computed revenue. Finance
wants only the big lines — revenue over 1,000 — for review.

**Task.** `df` has `[item, price, quantity]`. Add a column
`revenue = price * quantity`, keep only rows with `revenue > 1000`, preserve
the original row order, and **reset the index** (0..n-1).

**Example.**
```text
item  price  qty          item  price  qty  revenue
a     10     3       ->   b     500    3    1500
b     500    3            c     40     30   1200
c     40     30           d     250    5    1250
d     250    5
```

**Watch out.**
- `.copy()` before adding the column; `.reset_index(drop=True)` at the end.
""",

("pandas", "fill_missing_with_group_mean"): """
Income is missing for some customers — but blanket-filling with the overall
average smears Premium and Retail customers together. Fill each hole with the
mean of the customer's **own segment** instead.

**Task.** `df` has `[category, value]` with NaNs in `value`. Fill each missing
value with the mean of its own category. Keep every row in its original order
and index. Return the DataFrame.

**Example.**
```text
category  value          category  value
x         10.0           x         10.0
x         NaN      ->    x         10.0     # mean of x
y         20.0           y         20.0
y         NaN            y         25.0     # mean of y (20, 30)
```

**Hint.** `groupby(...).transform(...)` keeps the original shape — that's the
pattern this problem exists to drill.
""",

("pandas", "top2_per_dept"): """
HR wants a quick "top earners" view: the two highest salaries in every
department, best first.

**Task.** `df` has `[dept, employee, salary]`. Return the 2 highest-paid per
dept, sorted by **dept ascending then salary descending**, index reset.

**Example.**
```text
dept   employee  salary        Eng    Bob   150
Eng    Ann       120      ->   Eng    Ann   120
Eng    Bob       150           Sales  Eve   110
Eng    Cid        90           Sales  Dan    80
...                            Ops    Fay    70
```

**Hint.** Sort by salary first, then `groupby("dept").head(2)`.
""",

("pandas", "total_spent_per_customer"): """
Two tables, one question — the everyday join: how much has each customer spent
with us, biggest spender first?

**Task.** `orders[order_id, customer_id, amount]`,
`customers[customer_id, name]`. Return a DataFrame `[name, total]` of total
spend per customer **who placed at least one order**, sorted by total
descending then name ascending, index reset.

**Example.**
```text
-> name   total
   Bob    300.0
   Cara   100.0
   Alice   75.0
# Drew never ordered — he doesn't appear
```

**Watch out.**
- Merge first, then group; customers with no orders drop out naturally.
""",

("pandas", "pivot_units"): """
Sales are logged long-form (one row per sale) but the report is a grid: dates
down the side, products across the top, units in the cells.

**Task.** `df` has `[date, product, units]`. Build a pivot table: index =
date, columns = product, values = **summed** units, missing combinations
filled with **0**. Sort index and columns ascending.

**Example.**
```text
date        product units        product      A  B
2024-01-01  A       5       ->   2024-01-01   5  2
2024-01-01  B       2            2024-01-02   7  0
2024-01-02  A       3            2024-01-03   0  6
...
```

**Watch out.**
- `aggfunc="sum"`, `fill_value=0` — duplicate (date, product) pairs must add.
""",

("pandas", "rolling_mean_3"): """
Same smoothing idea as the numpy moving average, but in pandas — and this time
the report keeps the early rows, averaging whatever is available so far.

**Task.** `df` has `[day, value]`, already ordered by day. Add a column
`rolling3` = rolling mean of `value`, window 3, `min_periods=1`. Return the
DataFrame.

**Example.**
```text
day value        day value rolling3
1   10.0         1   10.0  10.0
2   20.0    ->   2   20.0  15.0     # (10+20)/2
3   30.0         3   30.0  20.0     # (10+20+30)/3
4   40.0         4   40.0  30.0
```

**Watch out.**
- `min_periods=1` is what keeps the first rows from being NaN.
""",

("pandas", "count_by_two_keys"): """
"Units by region *and* product" — the bread-and-butter two-key rollup that
turns raw rows into the table people actually read.

**Task.** `df` has `[region, product, units]`. Return a DataFrame
`[region, product, units]` where units is the **sum** per (region, product)
pair, sorted by region then product, index reset.

**Example.**
```text
region product units        region product units
N      A       1            N      A       6      # 1 + 5
N      B       2       ->   N      B       2
S      A       3            S      A       7      # 3 + 4
S      A       4
N      A       5
```

**Hint.** `groupby([...])[...].sum().reset_index()` then sort.
""",

("pandas", "bucket_ages"): """
The scorecard doesn't take raw age — it takes age *bands*. Cut a numeric
column into labelled buckets, the way every banking dataset does it.

**Task.** `df` has `[age]`. Add a **string** column `bucket`:
```text
"0-17"   for  0 <= age < 18
"18-34"  for 18 <= age < 35
"35-49"  for 35 <= age < 50
"50+"    for age >= 50
```
Return the DataFrame.

**Example.**
```text
age 17 -> "0-17"    age 18 -> "18-34"    age 50 -> "50+"
```

**Watch out.**
- Boundaries are left-inclusive: `pd.cut(..., right=False)`, then
  `.astype(str)` — the grader wants strings, not categoricals.
""",

("pandas", "drop_dupes_keep_last"): """
The events table logs every profile update, so most customers appear several
times. Downstream wants **one row per customer: the latest**. This
dedupe-to-latest is possibly the single most common ETL step in existence.

**Task.** `df` has `[user_id, ts, value]` with repeated user_ids. Keep only
each user's row with the largest `ts`, sort by user_id, reset the index.

**Example.**
```text
user_id ts  value        user_id ts  value
1       100 a            1       200 b
1       200 b       ->   2       75  d
2       50  c            3       10  e
2       75  d
3       10  e
```

**Hint.** Sort by `ts`, then `drop_duplicates("user_id", keep="last")`.
""",

("pandas", "rank_within_group"): """
"Where does each employee rank *within their own department*?" Global ranks
are easy; per-group ranks are the interview version.

**Task.** `df` has `[dept, employee, salary]`. Add an **integer** column
`rank` = dense rank of salary within each dept, highest salary = rank 1.
Return sorted by dept ascending then salary descending, index reset.

**Example.**
```text
dept  employee salary rank
Eng   Bob      150    1
Eng   Ann      120    2
Eng   Cid       90    3
Ops   Fay       70    1
...
```

**Hint.** `groupby("dept")["salary"].rank(method="dense", ascending=False)` —
then cast to int.
""",

("pandas", "share_of_group_total"): """
Raw units don't tell the story — the North region is just bigger. What each
row's product contributes **as a share of its own region** is the comparable
number.

**Task.** `df` has `[region, product, units]`. Add a float column
`share` = row's units / total units of its **region**. Keep original row
order and index. Return the DataFrame.

**Example.**
```text
region product units share
N      A       1     0.125    # region N total = 8
N      B       2     0.25
S      A       3     0.4286   # region S total = 7
S      A       4     0.5714
N      A       5     0.625
```

**Hint.** This is `transform("sum")` again — the same trick as the group-mean
fill, in share-of-total costume.
""",

("pandas", "flag_customers_without_orders"): """
Growth wants a re-engagement list: which customers have **never** ordered?
You could anti-join — or just flag everyone with a boolean and let them
filter.

**Task.** `orders[order_id, customer_id, amount]`,
`customers[customer_id, name]`. Return a DataFrame `[name, has_order]` — one
row per customer, `has_order` a **bool**. Sort by name ascending, index reset.

**Example.**
```text
-> name   has_order
   Alice  True
   Bob    True
   Cara   True
   Drew   False      # the re-engagement target
```

**Hint.** `customers["customer_id"].isin(orders["customer_id"])` is the whole
trick.
""",

("pandas", "monthly_txn_summary"): """
The transactions table is daily; the board pack is monthly. Roll it up:
how many transactions and how much value, per month.

**Task.** `df` has `[txn_date (YYYY-MM-DD strings), amount]`. Return one row
per month: `[month, total, n_txns]`, where month is the `"YYYY-MM"` prefix.
Sort by month ascending, index reset.

**Example.**
```text
txn_date    amount        month    total  n_txns
2024-01-05  120       ->  2024-01  200.0  2
2024-01-20  80            2024-02  300.0  3
2024-02-03  200           2024-03  150.0  1
...
```

**Hint.** `df["txn_date"].str[:7]` gets the month; named aggregation
(`.agg(total=("amount","sum"), n_txns=("amount","count"))`) gets both numbers
in one pass.
""",

("pandas", "melt_wide_sales"): """
Someone built the sales sheet in Excel: one row per product, one **column**
per month. Every tool downstream wants it long: one row per (product, month).
Reshaping wide→long is `melt` — and it's asked about constantly.

**Task.** `df` is `[product, jan, feb, mar]`. Melt to `[product, month,
sales]`, sort by product then month (alphabetical), reset index.

**Example.**
```text
product jan feb mar         product month sales
A       10  12  9      ->   A       feb   12
B       5   7   11          A       jan   10
                            A       mar   9
                            B       feb   7
                            ...
```

**Watch out.**
- `id_vars="product"`, `var_name="month"`, `value_name="sales"` — the exact
  column names matter to the grader.
""",

("pandas", "dept_salary_stats"): """
One question, three aggregates: per department, the average salary, the
headcount, and the top salary — with clean column names, in one pass. This is
what **named aggregation** is for.

**Task.** `df` has `[dept, employee, salary]`. Return one row per dept:
`[dept, avg_salary, n_employees, max_salary]`, sorted by dept ascending,
index reset.

**Example.**
```text
-> dept   avg_salary  n_employees  max_salary
   Eng    120.0       3            150
   Ops    70.0        1            70
   Sales  95.0        2            110
```

**Hint.**
```python
df.groupby("dept").agg(avg_salary=("salary", "mean"),
                       n_employees=("salary", "count"),
                       max_salary=("salary", "max")).reset_index()
```
""",
}
