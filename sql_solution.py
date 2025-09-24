#!/usr/bin/env python3
"""Run the SQL-only aggregation and write semicolon-delimited CSV."""
import sqlite3
import csv
import os
DB_PATH = 'sales.db'  # change to your sqlite file path if different
OUTPUT_CSV = 'output_sql_solution.csv'

SQL_QUERY = '''
SELECT
  c.customer_id AS Customer,
  c.age AS Age,
  oi.item AS Item,
  CAST(SUM(COALESCE(oi.quantity,0)) AS INTEGER) AS Quantity
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
JOIN order_items oi ON oi.order_id = o.order_id
WHERE c.age BETWEEN 18 AND 35
GROUP BY c.customer_id, c.age, oi.item
HAVING SUM(COALESCE(oi.quantity,0)) > 0
ORDER BY c.customer_id, oi.item;
'''

def main():
    if not os.path.exists(DB_PATH):
        raise FileNotFoundError(f"Database not found at {DB_PATH}. Put your sqlite file there or change DB_PATH.")
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(SQL_QUERY)
    rows = cur.fetchall()
    headers = [d[0] for d in cur.description]
    with open(OUTPUT_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        writer.writerow(headers)
        for r in rows:
            writer.writerow(r)
    conn.close()
    print(f"Wrote {OUTPUT_CSV} — {len(rows)} rows.")

if __name__ == '__main__':
    main()
