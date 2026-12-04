
import sqlite3
import pandas as pd
from pathlib import Path

CSV_PATH = Path(
    r"C:\Users\NIKHITHA\Downloads\metro+interstate+traffic+volume\Metro_Interstate_Traffic_Volume.csv\Metro_Interstate_Traffic_Volume.csv"
)

DB_PATH = Path(__file__).resolve().parent / "traffic.db"

def prepare_database():
    print("Reading CSV file...")

    df = pd.read_csv(CSV_PATH)

    print("CSV loaded successfully!")
    print("Total records:", len(df))

    if DB_PATH.exists():
        DB_PATH.unlink()

    connection = sqlite3.connect(DB_PATH)

    df.to_sql(
        "traffic_data",
        connection,
        if_exists="replace",
        index=False
    )

    connection.close()

    print("Database created successfully!")
    print("Database location:", DB_PATH)

if __name__ == "__main__":
    prepare_database()
