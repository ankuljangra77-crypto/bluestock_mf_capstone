import os
import pandas as pd

DATA_DIR = "data/processed"

def load_data():
    master_path = os.path.join(DATA_DIR, "fund_master.csv")
    if not os.path.exists(master_path):
        master_path = os.path.join(DATA_DIR, "1788499983024-b042c300-01_fund_master.csv")
    perf_path = os.path.join(DATA_DIR, "fund_metrics_summary.csv")
    if not os.path.exists(perf_path):
        perf_path = os.path.join(DATA_DIR, "1788499985420-bb134abf-07_scheme_performance.csv")

    master = pd.read_csv(master_path)
    perf = pd.read_csv(perf_path)

    # Try merging master & perf even if column names differ (e.g., scheme vs scheme_name)
    perf_name_col = next((c for c in ["scheme", "scheme_name", "fund_name"] if c in perf.columns), None)
    master_name_col = next((c for c in ["scheme_name", "fund_name", "scheme"] if c in master.columns), None)

    if perf_name_col and master_name_col:
        df = pd.merge(
            perf,
            master,
            left_on=perf_name_col,
            right_on=master_name_col,
            how="left",
            suffixes=("", "_master")
        )
    else:
        df = perf.copy()

    # Fallback: if risk_grade is missing after merge, derive it from annual_volatility_pct
    risk_col = next((c for c in df.columns if "risk" in c.lower()), None)
    if (risk_col is None or df[risk_col].isna().all()) and "annual_volatility_pct" in df.columns:
        df["risk_grade"] = pd.qcut(
            df["annual_volatility_pct"].rank(method="first"),
            q=3,
            labels=["Low", "Moderate", "High"]
        )
        risk_col = "risk_grade"

    return df, risk_col

def recommend_funds(risk_appetite: str, top_n: int = 3):
    df, risk_col = load_data()
    sharpe_col = "sharpe_ratio" if "sharpe_ratio" in df.columns else next((c for c in df.columns if "sharpe" in c.lower()), None)
    name_col = "scheme" if "scheme" in df.columns else next((c for c in df.columns if "scheme" in c.lower() or "fund" in c.lower()), df.columns[0])

    if not risk_col or not sharpe_col:
        raise ValueError(f"Required columns not found. Available columns: {list(df.columns)}")

    filtered = df[df[risk_col].astype(str).str.contains(risk_appetite.strip(), case=False, na=False)]
    if filtered.empty:
        print(f"\nNo funds matched risk grade '{risk_appetite}'. Available risk grades:")
        print(df[risk_col].dropna().unique())
        return

    top_funds = filtered.sort_values(sharpe_col, ascending=False).head(top_n)
    cols_to_show = [c for c in [name_col, "category", risk_col, sharpe_col, "cagr_3y_pct", "annual_volatility_pct"] if c in top_funds.columns]

    print(f"\n=== Top {top_n} Recommended Funds for '{risk_appetite.title()}' Risk Appetite ===")
    print(top_funds[cols_to_show].to_string(index=False))

if __name__ == "__main__":
    choice = input("Enter your risk appetite (Low / Moderate / High): ")
    recommend_funds(choice, top_n=3)