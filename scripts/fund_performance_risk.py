import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd

PROCESSED_DIR = Path("data/processed")
DB_PATH = Path("data/mutual_funds.db")
OUT_CSV = PROCESSED_DIR / "fund_metrics_summary.csv"

RISK_FREE_RATE = 0.065  # 6.5% approx India 10Y G-Sec / T-Bill benchmark
TRADING_DAYS = 252


def compute_metrics(file_path: Path) -> dict | None:
    df = pd.read_csv(file_path)

    # Date aur NAV columns auto-detect karo
    date_col = next((c for c in df.columns if "date" in c.lower()), None)
    nav_col = next((c for c in df.columns if "nav" in c.lower()), None)
    if not date_col or not nav_col:
        print(f"⚠ Skipped {file_path.name}: date ya nav column nahi mila.")
        return None

    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
    df[nav_col] = pd.to_numeric(df[nav_col], errors="coerce")
    df = df.dropna(subset=[date_col, nav_col]).sort_values(date_col).reset_index(drop=True)

    if len(df) < 30:
        print(f"⚠ Skipped {file_path.name}: enough data points nahi hain ({len(df)}).")
        return None

    df["daily_return"] = df[nav_col].pct_change()
    daily_returns = df["daily_return"].dropna()

    start_date = df[date_col].iloc[0]
    end_date = df[date_col].iloc[-1]
    start_nav = df[nav_col].iloc[0]
    end_nav = df[nav_col].iloc[-1]
    years = max((end_date - start_date).days / 365.25, 0.01)

    # Core Performance & Risk Metrics
    total_return_pct = ((end_nav / start_nav) - 1) * 100
    cagr_pct = ((end_nav / start_nav) ** (1 / years) - 1) * 100
    annual_volatility_pct = daily_returns.std() * np.sqrt(TRADING_DAYS) * 100

    excess_annual_return = (daily_returns.mean() * TRADING_DAYS) - RISK_FREE_RATE
    sharpe_ratio = excess_annual_return / (daily_returns.std() * np.sqrt(TRADING_DAYS)) if daily_returns.std() > 0 else np.nan

    # Max Drawdown
    cum_max = df[nav_col].cummax()
    drawdown = (df[nav_col] - cum_max) / cum_max
    max_drawdown_pct = drawdown.min() * 100

    # Trailing Returns (1Y, 3Y, 5Y)
    def trailing_return(yr: int):
        target_date = end_date - pd.DateOffset(years=yr)
        past = df[df[date_col] <= target_date]
        if past.empty:
            return None
        past_nav = past[nav_col].iloc[-1]
        if yr == 1:
            return round(((end_nav / past_nav) - 1) * 100, 2)
        return round((((end_nav / past_nav) ** (1 / yr)) - 1) * 100, 2)

    scheme_label = file_path.stem.replace("live_nav_", "").replace("_", " ").title()

    return {
        "scheme": scheme_label,
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d"),
        "data_points": len(df),
        "latest_nav": round(end_nav, 2),
        "total_return_pct": round(total_return_pct, 2),
        "cagr_pct": round(cagr_pct, 2),
        "return_1y_pct": trailing_return(1),
        "cagr_3y_pct": trailing_return(3),
        "cagr_5y_pct": trailing_return(5),
        "annual_volatility_pct": round(annual_volatility_pct, 2),
        "sharpe_ratio": round(sharpe_ratio, 3),
        "max_drawdown_pct": round(max_drawdown_pct, 2),
    }


def main():
    live_files = sorted(PROCESSED_DIR.glob("live_nav_*.csv"))
    if not live_files:
        print("data/processed/ mein live_nav_*.csv files nahi mili!")
        return

    results = []
    for f in live_files:
        metrics = compute_metrics(f)
        if metrics:
            results.append(metrics)

    summary_df = pd.DataFrame(results).sort_values("sharpe_ratio", ascending=False)
    summary_df.to_csv(OUT_CSV, index=False)

    # SQLite DB mein bhi table save karo
    conn = sqlite3.connect(DB_PATH)
    summary_df.to_sql("fund_metrics_summary", conn, if_exists="replace", index=False)
    conn.close()

    print("\n=== Fund Performance & Risk Metrics Summary ===\n")
    print(summary_df[["scheme", "latest_nav", "cagr_pct", "return_1y_pct", "annual_volatility_pct", "sharpe_ratio", "max_drawdown_pct"]].to_string(index=False))
    print(f"\n✔ Saved CSV: {OUT_CSV}")
    print(f"✔ Loaded table 'fund_metrics_summary' into {DB_PATH}")


if __name__ == "__main__":
    main()