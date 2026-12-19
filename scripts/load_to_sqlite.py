import sqlite3
from pathlib import Path
import pandas as pd

PROCESSED_DIR = Path("data/processed")
DB_PATH = Path("data/mutual_funds.db")


def main():
    csv_files = sorted(PROCESSED_DIR.glob("*.csv"))
    if not csv_files:
        print("data/processed/ mein koi CSV file nahi mili!")
        return

    conn = sqlite3.connect(DB_PATH)
    print(f"Connected to SQLite DB: {DB_PATH}\n")

    for file_path in csv_files:
        table_name = file_path.stem.lower().replace(" ", "_").replace("-", "_")
        df = pd.read_csv(file_path)
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        print(f"✔ Loaded {len(df)} rows into table '{table_name}'")

    # Verify tables created
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [row[0] for row in cursor.fetchall()]
    print(f"\nTotal tables in DB ({len(tables)}): {tables}")

    conn.close()
    print("\nDatabase loading complete!")


if __name__ == "__main__":
    main()
    