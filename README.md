# Sales Analysis with Python and SQL

A practice project that cleans sales data, stores it in SQLite, answers business questions with SQL and charts the monthly revenue trend.

The data is randomly generated sample data, so the results do not describe a real business.

## Questions

1. Which region earns the most revenue?
2. What are the top 3 products by revenue?
3. What is the best-selling product (by revenue) in each region?
4. How does revenue change month by month?

## Tools

Python, pandas, SQLite (`sqlite3`), Matplotlib

## Steps

1. Generate 500 sample orders and add 10 duplicate rows.
2. Remove duplicates, fill blank quantities with 1 (an assumption) and calculate revenue.
3. Save the clean data to a SQLite database.
4. Query it with SQL, including the `RANK()` window function.
5. Plot monthly revenue as a bar chart.

## Findings (sample data)

- West had the highest revenue (INR 28,81,500).
- Laptops were the top product (INR 59,40,000).
- Laptops also ranked first in every region.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib
python sales_analysis.py
```

The script creates `sales_raw.csv`, `sales.db` and `monthly_revenue.png`.
