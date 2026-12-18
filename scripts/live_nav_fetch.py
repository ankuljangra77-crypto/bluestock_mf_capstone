import requests
import pandas as pd
from pathlib import Path

OUT_DIR = Path("data/raw")
OUT_DIR.mkdir(parents=True, exist_ok=True)

SCHEMES = {
    125497: "hdfc_top_100_direct",
    119551: "sbi_bluechip",
    120503: "icici_bluechip",
    118632: "nippon_large_cap",
    119092: "axis_bluechip",
    120841: "kotak_bluechip",
}

def fetch_scheme_nav(code: int, name: str):
    url = f"https://api.mfapi.in/mf/{code}"
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    payload = resp.json()

    meta = payload.get("meta", {})
    df = pd.DataFrame(payload.get("data", []))
    df["scheme_code"] = code
    df["scheme_name"] = meta.get("scheme_name", name)
    df["fund_house"] = meta.get("fund_house", "")

    out_path = OUT_DIR / f"live_nav_{code}_{name}.csv"
    df.to_csv(out_path, index=False)
    print(f"Saved {len(df)} rows -> {out_path}")

if __name__ == "__main__":
    for code, name in SCHEMES.items():
        try:
            fetch_scheme_nav(code, name)
        except Exception as e:
            print(f"Failed for {code} ({name}): {e}")