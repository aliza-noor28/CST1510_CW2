"""
records.py - Week 10: your API data, stored in the 'records' table.

The table is created from raw.csv, so its columns are whatever your data has.
Each row can be found by its row_id (SQLite's built-in rowid).
"""

"""
Now handles data operations for all three datasets

Datasets:
1. COVID-19
2. Cybersecurity
3. Customer Support
"""
import pandas as pd

# Database table names for each dataset
DATASET_TABLES = {"covid": "records", 
                  "cybersecurity": "cybersecurity_records", 
                  "customer_support": "customer_support_tickets"}


def get_table(dataset):
    """Return the database table for the selected dataset"""

    if dataset not in DATASET_TABLES:
        raise ValueError(f"Unknown dataset: {dataset}")

    return DATASET_TABLES[dataset]

def load_csv(conn, csv_path, dataset = "covid"):
    """Copy a CSV file into its respective database table. Returns the number of rows."""

    df = pd.read_csv(csv_path)
    table = get_table(dataset)
    df.to_sql(table, conn, if_exists="replace", index=False)

    return len(df)


def get_columns(conn, dataset = "covid"):
    """The column names of the selected dataset"""

    cur = conn.cursor()
    table = get_table(dataset)
    cur.execute(f"SELECT * FROM {table} LIMIT 0")

    return [column[0] for column in cur.description]


def get_all_records(conn, dataset = "covid"):
    """Every row, as a table, with a row_id column at the front."""

    table = get_table(dataset)

    return pd.read_sql(f"SELECT rowid AS row_id, * FROM {table}", conn)


def count_records(conn, dataset = "covid"):
    """Count records in the selected dataset"""

    cur = conn.cursor()
    table = get_table(dataset)
    cur.execute(f"SELECT COUNT(*) FROM {table}")

    return cur.fetchone()[0]


def _check_column(conn, column, dataset = "covid"):
    """A ? can protect a value but not a column NAME, so names are checked against the real list."""

    if column not in get_columns(conn, dataset):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text, dataset = "covid"):
    """Rows where a column contains some text."""

    _check_column(conn, column, dataset)
    table = get_table(dataset)
    sql = f'SELECT rowid AS row_id, * FROM "{table}" WHERE "{column}" LIKE ?'

    return pd.read_sql(sql, conn, params=(f"%{text}%",))


def add_record(conn, values, dataset = "covid"):
    """INSERT one row. 'values' is a dictionary {column: value}."""

    table= get_table(dataset)

    for column in values:
        _check_column(conn, column, dataset)

    if not values:
        raise ValueError("No values provided")

    names = ", ".join(f'"{column}"' for column in values)
    marks = ", ".join("?" for _ in values)
    cur = conn.cursor()
    cur.execute(f'INSERT INTO "{table}" ({names}) VALUES ({marks})', tuple(values.values()))
    conn.commit()


def update_record(conn, row_id, column, value, dataset = "covid"):
    """UPDATE one value in one row. Returns how many rows changed (0 if the row_id does not exist)."""

    table = get_table(dataset)
    _check_column(conn, column, dataset)
    cur = conn.cursor()
    cur.execute(f'UPDATE "{table}" SET "{column}" = ? WHERE rowid = ?', (value, row_id))
    conn.commit()

    return cur.rowcount


def delete_record(conn, row_id, dataset = "covid"):
    """DELETE one row. Returns how many rows were deleted."""

    table = get_table(dataset)
    cur = conn.cursor()
    cur.execute(f'DELETE FROM "{table}" WHERE rowid = ?', (row_id,))
    conn.commit()
    
    return cur.rowcount