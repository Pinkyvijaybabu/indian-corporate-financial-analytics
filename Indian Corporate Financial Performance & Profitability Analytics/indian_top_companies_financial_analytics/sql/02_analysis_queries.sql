-- 1. Overall financial KPIs
SELECT COUNT(*) AS companies,
       SUM(revenue_inr_crore) AS total_revenue_inr_crore,
       SUM(profit_inr_crore) AS total_profit_inr_crore,
       100.0 * SUM(profit_inr_crore) / NULLIF(SUM(revenue_inr_crore),0) AS overall_profit_margin_pct,
       AVG(revenue_growth_pct) AS avg_revenue_growth_pct
FROM companies;

-- 2. Industry performance
SELECT industry, COUNT(*) AS company_count,
       SUM(revenue_inr_crore) AS total_revenue_inr_crore,
       SUM(profit_inr_crore) AS total_profit_inr_crore,
       100.0 * SUM(profit_inr_crore) / NULLIF(SUM(revenue_inr_crore),0) AS weighted_profit_margin_pct,
       AVG(revenue_growth_pct) AS avg_growth_pct
FROM companies
GROUP BY industry
ORDER BY total_revenue_inr_crore DESC;

-- 3. Top 10 companies by revenue
SELECT rank, company_name, industry, revenue_inr_crore, profit_inr_crore
FROM companies ORDER BY revenue_inr_crore DESC LIMIT 10;

-- 4. Loss-making companies
SELECT company_name, industry, revenue_inr_crore, profit_inr_crore, profit_margin_pct
FROM companies WHERE profit_inr_crore < 0 ORDER BY profit_inr_crore;

-- 5. Revenue growth leaders
SELECT company_name, industry, revenue_growth_pct
FROM companies ORDER BY revenue_growth_pct DESC LIMIT 10;

-- 6. Headquarters concentration
SELECT headquarters, COUNT(*) AS company_count,
       SUM(revenue_inr_crore) AS total_revenue_inr_crore
FROM companies GROUP BY headquarters ORDER BY company_count DESC;

-- 7. Companies with high revenue but below-median profit margin
SELECT company_name, industry, revenue_inr_crore, profit_margin_pct
FROM companies
WHERE revenue_inr_crore >= (SELECT AVG(revenue_inr_crore) FROM companies)
  AND profit_margin_pct < (SELECT AVG(profit_margin_pct) FROM companies)
ORDER BY revenue_inr_crore DESC;
