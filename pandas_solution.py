#!/usr/bin/env python3
"""Read tables from SQLite, aggregate with pandas, and write semicolon-delimited CSV."""
import sqlite3
import pandas as pd
import os

DB_PATH = 'sales.db'  # change if needed
OUTPUT_CSV = 'output_pandas_solution.csv'

def main():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"Database not found at {DB_PATH}. Put your sqlite file there or change DB_PATH.")
    conn = sqlite3.connect(DB_PATH)

    # Read tables - update these queries if your table names differ
    customers = pd.read_sql_query("SELECT * FROM customers", conn)
    orders = pd.read_sql_query("SELECT * FROM orders", conn)
    order_items = pd.read_sql_query("SELECT * FROM order_items", conn)

    conn.close()

    # Merge tables: orders -> order_items -> customers
    merged = orders.merge(order_items, on='order_id', how='inner')
    merged = merged.merge(customers, on='customer_id', how='inner')

    # Replace NULL quantities with 0 and ensure integers
    merged['quantity'] = merged['quantity'].fillna(0).astype(int)

    # Filter ages 18-35 inclusive
    merged = merged[(merged['age'] >= 18) & (merged['age'] <= 35)]

    # Aggregate per customer, age, item
    agg = merged.groupby(['customer_id', 'age', 'item'], as_index=False)['quantity'].sum()
    agg = agg[agg['quantity'] > 0]  # omit zero totals

    # Rename columns to requested output names and sort
    agg = agg.rename(columns={'customer_id': 'Customer', 'age': 'Age', 'item': 'Item', 'quantity': 'Quantity'})
    agg = agg.sort_values(['Customer', 'Item'])

    # Write to semicolon-delimited CSV
    agg.to_csv(OUTPUT_CSV, sep=';', index=False)
    print(f"Wrote {OUTPUT_CSV} — {len(agg)} rows.")

if __name__ == '__main__':
    main()
