# Data Dictionary — Bluestock Mutual Fund Analytics Capstone

This document defines the datasets, columns, data types, and business definitions used in the SQLite database (`bluestock_mf.db` / `mutual_funds.db`) and processed CSV files (`data/processed/`).

## 1. Fund Master (`01_fund_master.csv` / `dim_fund`)
| Column | Data Type | Business Definition | Source |
|---|---|---|---|
| `amfi_code` / `scheme_code` | INTEGER (PK) | Unique AMFI identifier for each mutual fund scheme | AMFI / Capstone Dataset |
| `scheme_name` | TEXT | Official name of the mutual fund scheme | AMFI / Capstone Dataset |
| `fund_house` | TEXT | Asset Management Company (AMC) managing the scheme | Capstone Dataset |
| `category` | TEXT | Primary category (Equity, Debt, Hybrid, etc.) | Capstone Dataset |
| `sub_category` | TEXT | Specific classification (Large Cap, Small Cap, etc.) | Capstone Dataset |
| `expense_ratio` | REAL | Annual fee charged by the fund (% of AUM; validated 0.1%–2.5%) | Capstone Dataset |

## 2. NAV History (`02_nav_history.csv` / `fact_nav`)
| Column | Data Type | Business Definition | Source |
|---|---|---|---|
| `scheme_code` / `amfi_code` | INTEGER (FK) | Links to Fund Master | Capstone Dataset / `mfapi.in` |
| `date` | TEXT (ISO Date) | Trading date (`YYYY-MM-DD`); holidays/weekends forward-filled | Capstone Dataset / `mfapi.in` |
| `nav` | REAL | Net Asset Value per unit in INR (validated > 0) | Capstone Dataset / `mfapi.in` |

## 3. AUM by Fund House (`03_aum_by_fund_house.csv` / `fact_aum`)
| Column | Data Type | Business Definition | Source |
|---|---|---|---|
| `fund_house` | TEXT | Name of the Asset Management Company | AMFI / Capstone Dataset |
| `aum_cr` | REAL | Assets Under Management in INR Crores | AMFI / Capstone Dataset |
| `as_of_date` | TEXT | Reporting period date | AMFI / Capstone Dataset |

## 4. Monthly SIP Inflows (`04_monthly_sip_inflows.csv`)
| Column | Data Type | Business Definition | Source |
|---|---|---|---|
| `month` | TEXT | Reporting month (`YYYY-MM`) | AMFI / Capstone Dataset |
| `sip_inflow_cr` | REAL | Total monthly SIP contribution in INR Crores | AMFI / Capstone Dataset |
| `active_sip_accounts` | INTEGER | Total active SIP accounts in that month | AMFI / Capstone Dataset |

## 5. Investor Transactions (`08_investor_transactions.csv` / `fact_transactions`)
| Column | Data Type | Business Definition | Source |
|---|---|---|---|
| `transaction_date` | TEXT | Date of transaction (`YYYY-MM-DD`) | Capstone Dataset |
| `transaction_type` | TEXT | Standardized enum: `SIP`, `Lumpsum`, or `Redemption` | Capstone Dataset |
| `amount` | REAL | Transaction value in INR (validated > 0) | Capstone Dataset |
| `state` | TEXT | Indian state of the investor | Capstone Dataset |
| `kyc_status` | TEXT | Standardized KYC verification status | Capstone Dataset |

## 6. Scheme Performance (`07_scheme_performance.csv` / `fact_performance`)
| Column | Data Type | Business Definition | Source |
|---|---|---|---|
| `scheme_name` | TEXT | Official name of the scheme | Capstone Dataset |
| `return_1y` / `return_3y` / `return_5y` | REAL | Trailing annualized returns (%) | Capstone Dataset |
| `sharpe_ratio` | REAL | Risk-adjusted return metric | Calculated / Dataset |
| `alpha` | REAL | Excess return over benchmark | Calculated / Dataset |
| `expense_ratio` | REAL | Annual expense ratio (%) | Capstone Dataset |

## 7. Portfolio Holdings (`09_portfolio_holdings.csv`)
| Column | Data Type | Business Definition | Source |
|---|---|---|---|
| `scheme_code` | INTEGER (FK) | Links to Fund Master | Capstone Dataset |
| `stock_name` | TEXT | Underlying equity/debt holding name | Capstone Dataset |
| `sector` | TEXT | Industry sector (Banking, IT, Pharma, etc.) | Capstone Dataset |
| `weight_pct` | REAL | Portfolio allocation percentage | Capstone Dataset |

## 8. Other Reference Tables
- **`05_category_inflows.csv`:** Monthly net inflows across fund categories.
- **`06_industry_folio_count.csv`:** Total mutual fund investor folios over time.
- **`10_benchmark_indices.csv`:** Historical values of benchmark indices (e.g., Nifty 50) for performance comparison.
- **`fund_metrics_summary.csv`:** Computed Day 3 live NAV metrics (`cagr_pct`, `annual_volatility_pct`, `sharpe_ratio`, `max_drawdown_pct`).