import sqlite3
from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"
OUT_DIR = BASE_DIR / "outputs" / "metrics"
OUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

# Load scheme performance & benchmark data
perf = pd.read_sql_query("SELECT * FROM scheme_performance", conn)
nav = pd.read_sql_query("SELECT * FROM nav_history", conn)
conn.close()

# 1. Calculate daily returns per scheme from NAV history
nav["date"] = pd.to_datetime(nav["date"])
nav = nav.sort_values(["amfi_code", "date"])
nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()

RISK_FREE_DAILY = 0.065 / 252  # ~6.5% annual risk-free rate

rows = []
for code, grp in nav.groupby("amfi_code"):
    rets = grp["daily_return"].dropna()
    if len(rets) < 30:
        continue

    ann_return = rets.mean() * 252
    ann_vol = rets.std() * np.sqrt(252)
    sharpe = (ann_return - 0.065) / ann_vol if ann_vol > 0 else np.nan

    # Sortino ratio (downside deviation only)
    downside = rets[rets < RISK_FREE_DAILY]
    down_std = downside.std() * np.sqrt(252) if len(downside) > 0 else np.nan
    sortino = (ann_return - 0.065) / down_std if down_std and down_std > 0 else np.nan

    # Historical VaR (95%)
    var_95 = np.percentile(rets, 5)

    # Max Drawdown
    cum = (1 + rets).cumprod()
    peak = cum.cummax()
    drawdown = (cum - peak) / peak
    max_dd = drawdown.min()

    rows.append({
        "amfi_code": code,
        "ann_return_pct": round(ann_return * 100, 2),
        "ann_volatility_pct": round(ann_vol * 100, 2),
        "sharpe_ratio": round(sharpe, 3),
        "sortino_ratio": round(sortino, 3) if pd.notna(sortino) else None,
        "var_95_daily_pct": round(var_95 * 100, 2),
        "max_drawdown_pct": round(max_dd * 100, 2),
    })

metrics_df = pd.DataFrame(rows)

# Merge scheme names if available
if "amfi_code" in perf.columns and "scheme_name" in perf.columns:
    names = perf[["amfi_code", "scheme_name", "category"]].drop_duplicates()
    metrics_df = metrics_df.merge(names, on="amfi_code", how="left")

# Sort & save required deliverable CSVs
sharpe_ranks = metrics_df.sort_values("sharpe_ratio", ascending=False)
sharpe_ranks.to_csv(OUT_DIR / "fund_sharpe_ranks.csv", index=False)

var_dd = metrics_df[["amfi_code", "scheme_name", "var_95_daily_pct", "max_drawdown_pct", "ann_volatility_pct"]].sort_values("max_drawdown_pct")
var_dd.to_csv(OUT_DIR / "var_drawdown_summary.csv", index=False)

print("TOP 5 SCHEMES BY SHARPE & SORTINO RATIO:")
print(sharpe_ranks[["scheme_name", "sharpe_ratio", "sortino_ratio", "var_95_daily_pct", "max_drawdown_pct"]].head(5).to_string(index=False))
print(f"\nSaved files in: {OUT_DIR}")