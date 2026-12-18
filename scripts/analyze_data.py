<<<<<<< HEAD
import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"

conn = sqlite3.connect(DB_PATH)

print("=" * 60)
print("1. TOP 5 FUND HOUSES BY LATEST AUM")
q1 = """
SELECT fund_house, date, ROUND(aum_lakh_crore, 2) AS aum_lakh_cr, num_schemes
FROM aum_by_fund_house
WHERE date = (SELECT MAX(date) FROM aum_by_fund_house)
ORDER BY aum_lakh_crore DESC
LIMIT 5;
"""
print(pd.read_sql_query(q1, conn).to_string(index=False))

print("\n" + "=" * 60)
print("2. LATEST 5 MONTHS SIP INFLOWS")
q2 = """
SELECT month, sip_inflow_crore, active_sip_accounts_crore, yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month DESC
LIMIT 5;
"""
print(pd.read_sql_query(q2, conn).to_string(index=False))

print("\n" + "=" * 60)
print("3. TOP 5 SCHEMES BY 3-YEAR RETURN (%)")
q3 = """
SELECT scheme_name, category, return_3yr_pct, alpha, sharpe_ratio, morningstar_rating
FROM scheme_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;
"""
print(pd.read_sql_query(q3, conn).to_string(index=False))

print("\n" + "=" * 60)
print("4. TOP 5 STATES BY TOTAL INVESTOR TRANSACTION AMOUNT")
q4 = """
SELECT state, COUNT(*) AS txns, ROUND(SUM(amount_inr) / 10000000.0, 2) AS total_crore
FROM investor_transactions
GROUP BY state
ORDER BY total_crore DESC
LIMIT 5;
"""
print(pd.read_sql_query(q4, conn).to_string(index=False))

print("\n" + "=" * 60)
print("5. TOP 5 SECTORS IN PORTFOLIO HOLDINGS (AVG WEIGHT %)")
q5 = """
SELECT sector, COUNT(*) AS holdings_count, ROUND(AVG(weight_pct), 2) AS avg_weight_pct
FROM portfolio_holdings
GROUP BY sector
ORDER BY holdings_count DESC
LIMIT 5;
"""
print(pd.read_sql_query(q5, conn).to_string(index=False))

=======
import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"

conn = sqlite3.connect(DB_PATH)

print("=" * 60)
print("1. TOP 5 FUND HOUSES BY LATEST AUM")
q1 = """
SELECT fund_house, date, ROUND(aum_lakh_crore, 2) AS aum_lakh_cr, num_schemes
FROM aum_by_fund_house
WHERE date = (SELECT MAX(date) FROM aum_by_fund_house)
ORDER BY aum_lakh_crore DESC
LIMIT 5;
"""
print(pd.read_sql_query(q1, conn).to_string(index=False))

print("\n" + "=" * 60)
print("2. LATEST 5 MONTHS SIP INFLOWS")
q2 = """
SELECT month, sip_inflow_crore, active_sip_accounts_crore, yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month DESC
LIMIT 5;
"""
print(pd.read_sql_query(q2, conn).to_string(index=False))

print("\n" + "=" * 60)
print("3. TOP 5 SCHEMES BY 3-YEAR RETURN (%)")
q3 = """
SELECT scheme_name, category, return_3yr_pct, alpha, sharpe_ratio, morningstar_rating
FROM scheme_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;
"""
print(pd.read_sql_query(q3, conn).to_string(index=False))

print("\n" + "=" * 60)
print("4. TOP 5 STATES BY TOTAL INVESTOR TRANSACTION AMOUNT")
q4 = """
SELECT state, COUNT(*) AS txns, ROUND(SUM(amount_inr) / 10000000.0, 2) AS total_crore
FROM investor_transactions
GROUP BY state
ORDER BY total_crore DESC
LIMIT 5;
"""
print(pd.read_sql_query(q4, conn).to_string(index=False))

print("\n" + "=" * 60)
print("5. TOP 5 SECTORS IN PORTFOLIO HOLDINGS (AVG WEIGHT %)")
q5 = """
SELECT sector, COUNT(*) AS holdings_count, ROUND(AVG(weight_pct), 2) AS avg_weight_pct
FROM portfolio_holdings
GROUP BY sector
ORDER BY holdings_count DESC
LIMIT 5;
"""
print(pd.read_sql_query(q5, conn).to_string(index=False))

>>>>>>> c46c3dd26cdc4b3abbee13816617c987e53bc16b
conn.close()