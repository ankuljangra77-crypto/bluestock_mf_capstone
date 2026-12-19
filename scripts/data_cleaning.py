from pathlib import Path
import pandas as pd

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    # Column names clean & lowercase karo
    df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]

    # Exact duplicate rows hatao
    df = df.drop_duplicates()

    # String columns ke extra spaces strip karo
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip().replace({"nan": None, "None": None, "": None})

    # Date columns ko YYYY-MM-DD format mein convert karo
    for col in df.columns:
        if "date" in col:
            parsed = pd.to_datetime(df[col], errors="coerce", dayfirst=True)
            if parsed.notna().sum() > 0:
                df[col] = parsed.dt.strftime("%Y-%m-%d")

    return df


def main():
    csv_files = sorted(RAW_DIR.glob("*.csv"))
    if not csv_files:
        print("data/raw/ mein koi CSV file nahi mili!")
        return

    print(f"Total {len(csv_files)} CSV files mili hain. Cleaning start...\n")
    for file_path in csv_files:
        df = pd.read_csv(file_path)
        before_rows = len(df)
        cleaned_df = clean_dataframe(df)
        after_rows = len(cleaned_df)

        out_path = PROCESSED_DIR / file_path.name
        cleaned_df.to_csv(out_path, index=False)
        print(f"✔ {file_path.name}: {before_rows} -> {after_rows} rows saved to {out_path}")

    print("\nData cleaning complete! Saari files data/processed/ mein save ho gayi hain.")


if __name__ == "__main__":
    main()