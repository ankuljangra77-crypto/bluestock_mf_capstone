-- ============================================================================
-- Bluestock Mutual Fund Analytics Capstone: SQL Analysis Queries
-- Database: data/mutual_funds.db (SQLite)
-- ============================================================================

-- 1. List all tables in the database
SELECT name AS table_name
FROM sqlite_master
WHERE type = 'table'
ORDER BY name;

-- 2. Rank funds by Risk-Adjusted Return (Sharpe Ratio)
SELECT
    scheme,
    latest_nav,
    cagr_pct,
    return_1y_pct,
    annual_volatility_pct,
    sharpe_ratio,
    max_drawdown_pct
FROM fund_metrics_summary
ORDER BY sharpe_ratio DESC;

-- 3. Top 3 Performing Funds by CAGR
SELECT
    scheme,
    cagr_pct,
    total_return_pct,
    cagr_3y_pct,
    cagr_5y_pct
FROM fund_metrics_summary
ORDER BY cagr_pct DESC
LIMIT 3;

-- 4. Risk vs Return Classification (using CASE statement)
SELECT
    scheme,
    cagr_pct,
    annual_volatility_pct,
    max_drawdown_pct,
    CASE
        WHEN annual_volatility_pct < 14 THEN 'Low-to-Moderate Volatility'
        WHEN annual_volatility_pct BETWEEN 14 AND 18 THEN 'Moderate Volatility'
        ELSE 'High Volatility'
    END AS risk_bucket,
    CASE
        WHEN sharpe_ratio >= 0.8 THEN 'Strong Risk-Adjusted'
        WHEN sharpe_ratio >= 0.4 THEN 'Average Risk-Adjusted'
        ELSE 'Weak Risk-Adjusted'
    END AS efficiency_tag
FROM fund_metrics_summary
ORDER BY cagr_pct DESC;

-- 5. Portfolio Summary KPIs (Averages, Best & Worst across tracked funds)
SELECT
    COUNT(*) AS total_funds_tracked,
    ROUND(AVG(cagr_pct), 2) AS avg_cagr_pct,
    ROUND(AVG(annual_volatility_pct), 2) AS avg_volatility_pct,
    ROUND(AVG(sharpe_ratio), 3) AS avg_sharpe_ratio,
    ROUND(MAX(cagr_pct), 2) AS highest_cagr_pct,
    ROUND(MIN(max_drawdown_pct), 2) AS worst_drawdown_pct
FROM fund_metrics_summary;

-- 6. Downside Risk Comparison (Sorted from least severe to worst drawdown)
SELECT
    scheme,
    max_drawdown_pct,
    return_1y_pct,
    ROUND(cagr_pct / ABS(max_drawdown_pct), 3) AS return_to_drawdown_ratio
FROM fund_metrics_summary
ORDER BY max_drawdown_pct DESC;