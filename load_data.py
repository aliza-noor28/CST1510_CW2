"""
load_data.py - Week 10: fill the database. Safe to run again.

Run it:  python load_data.py
"""

from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file

DATA_FOLDER = Path(__file__).parent / "DATA"


if __name__ == "__main__":
    
    conn = connect_database()

    # Create users table
    create_user_table(conn)

    # Dataset files and their corresponding dataset names
    datasets = {"covid": "raw.csv", 
               "cybersecurity": "cybersecurity.csv", 
               "customer_support": "customer_support.csv"}

    # Load all three datasets
    for dataset_name, file_name in datasets.items():
        csv_file = DATA_FOLDER / file_name
        if csv_file.exists():
            load_csv(conn, csv_file, dataset_name)
            total = count_records(conn, dataset_name)
            print(f"Loaded {total} rows into the {dataset_name} dataset")
        else:
            print(f"DATA/{file_name} not found")

    # Migrate existing users
    moved = migrate_users_file(conn, DATA_FOLDER / "users.txt")
    print(f"Moved {moved} user(s) from users.txt into the users table.")
    conn.close()

