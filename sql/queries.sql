-- ============================================================================
-- Bluestock Mutual Fund Analytics Capstone: 10 Analytical SQL Queries (Day 2)
-- Database: bluestock_mf.db (SQLite)
-- ============================================================================

-- 1. Top 5 Funds / Fund Houses by AUM
SELECT fund_house, aum_cr, as_of_date
FROM aum_by_fund_house
ORDER BY aum_cr DESC
LIMIT 5;

-- 2. Average NAV per Month across schemes
SELECT
    strftime('%Y-%m', date) AS month,
    scheme_code,
    ROUND(AVG(nav), 2) AS avg_monthly_nav
FROM nav_history
GROUP BY month, scheme_code
ORDER BY month DESC, avg_monthly_nav DESC;

-- 3. Monthly SIP Inflows Trend & YoY Growth (using LAG window function)
SELECT
    month,
    sip_inflow_cr,
    active_sip_accounts,
    LAG(sip_inflow_cr, 12) OVER (ORDER BY month) AS prev_year_inflow_cr,
    ROUND(
        ((sip_inflow_cr - LAG(sip_inflow_cr, 12) OVER (ORDER BY month))
        / LAG(sip_inflow_cr, 12) OVER (ORDER BY month)) * 100, 2
    ) AS yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month DESC;

-- 4. Investor Transactions Summary by State
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount), 2) AS total_amount_cr,
    ROUND(AVG(amount), 2) AS avg_ticket_size
FROM investor_transactions
GROUP BY state
ORDER BY total_amount_cr DESC;

-- 5. Funds with Expense Ratio < 1.0%
SELECT
    scheme_name,
    category,
    expense_ratio,
    return_1y,
    return_3y
FROM scheme_performance
WHERE expense_ratio < 1.0
ORDER BY return_3y DESC;

-- 6. Transaction Type Distribution (SIP vs Lumpsum vs Redemption)
SELECT
    transaction_type,
    COUNT(*) AS txn_count,
    ROUND(SUM(amount), 2) AS total_volume
FROM investor_transactions
GROUP BY transaction_type
ORDER BY total_volume DESC;

-- 7. Top 5 Performing Schemes by 3-Year Return
SELECT
    scheme_name,
    category,
    return_3y,
    sharpe_ratio,
    alpha
FROM scheme_performance
ORDER BY return_3y DESC
LIMIT 5;

-- 8. Top Sectors by Portfolio Holdings Weight
SELECT
    sector,
    COUNT(*) AS holdings_count,
    ROUND(AVG(weight_pct), 2) AS avg_weight_pct
FROM portfolio_holdings
GROUP BY sector
ORDER BY holdings_count DESC
LIMIT 10;

-- 9. Category-wise Net Inflows
SELECT
    category,
    ROUND(SUM(net_inflow_cr), 2) AS total_net_inflow_cr
FROM category_inflows
GROUP BY category
ORDER BY total_net_inflow_cr DESC;

-- 10. Risk-Adjusted Ranking of Tracked Live Funds (from Day 3 metrics table)
SELECT
    scheme,
    latest_nav,
    cagr_pct,
    annual_volatility_pct,
    sharpe_ratio,
    max_drawdown_pct
FROM fund_metrics_summary
ORDER BY sharpe_ratio DESC;