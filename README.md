# Data Engineer Assignment — Eastvantage

This repository contains two solutions for the Data Engineer assignment:

1. **sql_solution.py** — Pure SQL executed with Python (sqlite3).
2. **pandas_solution.py** — Pandas-based solution to load data, aggregate, and export.

## Requirements
- Python 3.8+
- sqlite3 (built-in)
- pandas (`pip install pandas`)

## How to Run

1. Place your SQLite database file (default: `sales.db`) in the same folder as the scripts.
2. Run the SQL solution:
   ```bash
   python sql_solution.py
   ```
   Output → `output_sql_solution.csv`

3. Run the Pandas solution:
   ```bash
   python pandas_solution.py
   ```
   Output → `output_pandas_solution.csv`

Both outputs are semicolon-delimited with the header:
```
Customer;Age;Item;Quantity
```

## Example Output
See `example_output.csv` for the sample provided in the assignment.
