<<<<<<< HEAD
import sqlite3
from pathlib import Path
import pandas as pd

# Project paths (No hard-coding!)
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# Mapping suffix -> SQLite table name
FILE_MAP = {
    "01_fund_master.csv": "fund_master",
    "02_nav_history.csv": "nav_history",
    "03_aum_by_fund_house.csv": "aum_by_fund_house",
    "04_monthly_sip_inflows.csv": "monthly_sip_inflows",
    "05_category_inflows.csv": "category_inflows",
    "06_industry_folio_count.csv": "industry_folio_count",
    "07_scheme_performance.csv": "scheme_performance",
    "08_investor_transactions.csv": "investor_transactions",
    "09_portfolio_holdings.csv": "portfolio_holdings",
    "10_benchmark_indices.csv": "benchmark_indices",
}


def find_file(suffix: str) -> Path:
    matches = list(RAW_DIR.glob(f"*{suffix}"))
    if not matches:
        raise FileNotFoundError(f"Could not find file ending with {suffix} in {RAW_DIR}")
    return matches[0]


def clean_nav_history(df: pd.DataFrame) -> pd.DataFrame:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amfi_code"] = df["amfi_code"].astype(str).str.strip()
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.dropna(subset=["date", "amfi_code", "nav"])
    df = df.drop_duplicates(subset=["amfi_code", "date"])

    # Fill weekends/holidays using full date range + ffill()
    full_range = pd.date_range(df["date"].min(), df["date"].max(), freq="D")
    filled_parts = []
    for code, group in df.groupby("amfi_code"):
        g = group.set_index("date").sort_index().reindex(full_range)
        g["amfi_code"] = code
        g["nav"] = g["nav"].ffill()
        g = g.dropna(subset=["nav"]).reset_index().rename(columns={"index": "date"})
        filled_parts.append(g[["amfi_code", "date", "nav"]])

    cleaned = pd.concat(filled_parts, ignore_index=True)
    cleaned["date"] = cleaned["date"].dt.strftime("%Y-%m-%d")
    return cleaned


def run_etl():
    print("Starting Bluestock MF ETL Pipeline...")
    conn = sqlite3.connect(DB_PATH)

    # 1. Create database tables using schema.sql
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    print(f"Schema loaded into {DB_PATH.name}")

    # 2. Load, clean, save processed CSVs, and insert into SQLite
    for suffix, table_name in FILE_MAP.items():
        file_path = find_file(suffix)
        df = pd.read_csv(file_path)

        # Clean amfi_code consistently across tables
        if "amfi_code" in df.columns:
            df["amfi_code"] = df["amfi_code"].astype(str).str.strip()

        # Special cleaning for nav_history (weekends/holidays ffill)
        if table_name == "nav_history":
            df = clean_nav_history(df)
        else:
            df = df.drop_duplicates()

        # Save cleaned CSV
        out_csv = PROCESSED_DIR / f"{table_name}.csv"
        df.to_csv(out_csv, index=False)

        # Load into SQLite
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        print(f"  [OK] {table_name}: {len(df):,} rows loaded")

    conn.close()
    print("\nETL Pipeline completed successfully!")


if __name__ == "__main__":
=======

import sqlite3
from pathlib import Path
import pandas as pd

# Project paths (No hard-coding!)
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# Mapping suffix -> SQLite table name
FILE_MAP = {
    "01_fund_master.csv": "fund_master",
    "02_nav_history.csv": "nav_history",
    "03_aum_by_fund_house.csv": "aum_by_fund_house",
    "04_monthly_sip_inflows.csv": "monthly_sip_inflows",
    "05_category_inflows.csv": "category_inflows",
    "06_industry_folio_count.csv": "industry_folio_count",
    "07_scheme_performance.csv": "scheme_performance",
    "08_investor_transactions.csv": "investor_transactions",
    "09_portfolio_holdings.csv": "portfolio_holdings",
    "10_benchmark_indices.csv": "benchmark_indices",
}


def find_file(suffix: str) -> Path:
    matches = list(RAW_DIR.glob(f"*{suffix}"))
    if not matches:
        raise FileNotFoundError(f"Could not find file ending with {suffix} in {RAW_DIR}")
    return matches[0]


def clean_nav_history(df: pd.DataFrame) -> pd.DataFrame:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amfi_code"] = df["amfi_code"].astype(str).str.strip()
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.dropna(subset=["date", "amfi_code", "nav"])
    df = df.drop_duplicates(subset=["amfi_code", "date"])

    # Fill weekends/holidays using full date range + ffill()
    full_range = pd.date_range(df["date"].min(), df["date"].max(), freq="D")
    filled_parts = []
    for code, group in df.groupby("amfi_code"):
        g = group.set_index("date").sort_index().reindex(full_range)
        g["amfi_code"] = code
        g["nav"] = g["nav"].ffill()
        g = g.dropna(subset=["nav"]).reset_index().rename(columns={"index": "date"})
        filled_parts.append(g[["amfi_code", "date", "nav"]])

    cleaned = pd.concat(filled_parts, ignore_index=True)
    cleaned["date"] = cleaned["date"].dt.strftime("%Y-%m-%d")
    return cleaned


def run_etl():
    print("Starting Bluestock MF ETL Pipeline...")
    conn = sqlite3.connect(DB_PATH)

    # 1. Create database tables using schema.sql
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    print(f"Schema loaded into {DB_PATH.name}")

    # 2. Load, clean, save processed CSVs, and insert into SQLite
    for suffix, table_name in FILE_MAP.items():
        file_path = find_file(suffix)
        df = pd.read_csv(file_path)

        # Clean amfi_code consistently across tables
        if "amfi_code" in df.columns:
            df["amfi_code"] = df["amfi_code"].astype(str).str.strip()

        # Special cleaning for nav_history (weekends/holidays ffill)
        if table_name == "nav_history":
            df = clean_nav_history(df)
        else:
            df = df.drop_duplicates()

        # Save cleaned CSV
        out_csv = PROCESSED_DIR / f"{table_name}.csv"
        df.to_csv(out_csv, index=False)

        # Load into SQLite
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        print(f"  [OK] {table_name}: {len(df):,} rows loaded")

    conn.close()
    print("\nETL Pipeline completed successfully!")


if __name__ == "__main__":
>>>>>>> c46c3dd26cdc4b3abbee13816617c987e53bc16b
    run_etl()