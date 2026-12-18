<<<<<<< HEAD
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set clean styling
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5.5)

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"
CHARTS_DIR = BASE_DIR / "outputs" / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

# 1. Top 5 Fund Houses by AUM
df_aum = pd.read_sql_query("""
    SELECT fund_house, aum_lakh_crore
    FROM aum_by_fund_house
    WHERE date = (SELECT MAX(date) FROM aum_by_fund_house)
    ORDER BY aum_lakh_crore DESC
    LIMIT 5;
""", conn)

plt.figure()
ax = sns.barplot(data=df_aum, x="aum_lakh_crore", y="fund_house", palette="Blues_r")
plt.title("Top 5 Mutual Fund Houses by Latest AUM (Lakh Crore ₹)", fontsize=13, fontweight="bold")
plt.xlabel("AUM (Lakh Crore ₹)")
plt.ylabel("")
for container in ax.containers:
    ax.bar_label(container, fmt="₹%.2fL Cr", padding=4)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "01_top5_fund_houses_aum.png", dpi=150)
plt.close()

# 2. Monthly SIP Inflows Trend
df_sip = pd.read_sql_query("""
    SELECT month, sip_inflow_crore
    FROM monthly_sip_inflows
    ORDER BY month ASC;
""", conn)

plt.figure()
sns.lineplot(data=df_sip, x="month", y="sip_inflow_crore", marker="o", linewidth=2.5, color="#1f77b4")
plt.title("Monthly SIP Inflow Growth Trend (₹ Crore)", fontsize=13, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("SIP Inflow (₹ Crore)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "02_monthly_sip_inflows.png", dpi=150)
plt.close()

# 3. Top 5 Schemes by 3-Year Return
df_ret = pd.read_sql_query("""
    SELECT scheme_name, return_3yr_pct
    FROM scheme_performance
    ORDER BY return_3yr_pct DESC
    LIMIT 5;
""", conn)

plt.figure()
ax = sns.barplot(data=df_ret, x="return_3yr_pct", y="scheme_name", palette="Greens_r")
plt.title("Top 5 Mutual Fund Schemes by 3-Year Return (%)", fontsize=13, fontweight="bold")
plt.xlabel("3-Year Return (%)")
plt.ylabel("")
for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=4)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "03_top5_schemes_3yr_return.png", dpi=150)
plt.close()

# 4. Top 5 Sectors by Portfolio Holdings Count
df_sec = pd.read_sql_query("""
    SELECT sector, COUNT(*) AS holdings_count
    FROM portfolio_holdings
    GROUP BY sector
    ORDER BY holdings_count DESC
    LIMIT 5;
""", conn)

plt.figure()
ax = sns.barplot(data=df_sec, x="sector", y="holdings_count", palette="Oranges_r")
plt.title("Top 5 Sectors by Number of Portfolio Holdings", fontsize=13, fontweight="bold")
plt.xlabel("Sector")
plt.ylabel("Holdings Count")
for container in ax.containers:
    ax.bar_label(container, padding=3)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "04_top5_sectors.png", dpi=150)
plt.close()

conn.close()
=======
import sqlite3
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set clean styling
sns.set_theme(style="whitegrid")
plt.rcParams["figure.figsize"] = (10, 5.5)

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "bluestock_mf.db"
CHARTS_DIR = BASE_DIR / "outputs" / "charts"
CHARTS_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

# 1. Top 5 Fund Houses by AUM
df_aum = pd.read_sql_query("""
    SELECT fund_house, aum_lakh_crore
    FROM aum_by_fund_house
    WHERE date = (SELECT MAX(date) FROM aum_by_fund_house)
    ORDER BY aum_lakh_crore DESC
    LIMIT 5;
""", conn)

plt.figure()
ax = sns.barplot(data=df_aum, x="aum_lakh_crore", y="fund_house", palette="Blues_r")
plt.title("Top 5 Mutual Fund Houses by Latest AUM (Lakh Crore ₹)", fontsize=13, fontweight="bold")
plt.xlabel("AUM (Lakh Crore ₹)")
plt.ylabel("")
for container in ax.containers:
    ax.bar_label(container, fmt="₹%.2fL Cr", padding=4)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "01_top5_fund_houses_aum.png", dpi=150)
plt.close()

# 2. Monthly SIP Inflows Trend
df_sip = pd.read_sql_query("""
    SELECT month, sip_inflow_crore
    FROM monthly_sip_inflows
    ORDER BY month ASC;
""", conn)

plt.figure()
sns.lineplot(data=df_sip, x="month", y="sip_inflow_crore", marker="o", linewidth=2.5, color="#1f77b4")
plt.title("Monthly SIP Inflow Growth Trend (₹ Crore)", fontsize=13, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("SIP Inflow (₹ Crore)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "02_monthly_sip_inflows.png", dpi=150)
plt.close()

# 3. Top 5 Schemes by 3-Year Return
df_ret = pd.read_sql_query("""
    SELECT scheme_name, return_3yr_pct
    FROM scheme_performance
    ORDER BY return_3yr_pct DESC
    LIMIT 5;
""", conn)

plt.figure()
ax = sns.barplot(data=df_ret, x="return_3yr_pct", y="scheme_name", palette="Greens_r")
plt.title("Top 5 Mutual Fund Schemes by 3-Year Return (%)", fontsize=13, fontweight="bold")
plt.xlabel("3-Year Return (%)")
plt.ylabel("")
for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=4)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "03_top5_schemes_3yr_return.png", dpi=150)
plt.close()

# 4. Top 5 Sectors by Portfolio Holdings Count
df_sec = pd.read_sql_query("""
    SELECT sector, COUNT(*) AS holdings_count
    FROM portfolio_holdings
    GROUP BY sector
    ORDER BY holdings_count DESC
    LIMIT 5;
""", conn)

plt.figure()
ax = sns.barplot(data=df_sec, x="sector", y="holdings_count", palette="Oranges_r")
plt.title("Top 5 Sectors by Number of Portfolio Holdings", fontsize=13, fontweight="bold")
plt.xlabel("Sector")
plt.ylabel("Holdings Count")
for container in ax.containers:
    ax.bar_label(container, padding=3)
plt.tight_layout()
plt.savefig(CHARTS_DIR / "04_top5_sectors.png", dpi=150)
plt.close()

conn.close()
>>>>>>> c46c3dd26cdc4b3abbee13816617c987e53bc16b
print(f"All 4 charts saved successfully in: {CHARTS_DIR}")