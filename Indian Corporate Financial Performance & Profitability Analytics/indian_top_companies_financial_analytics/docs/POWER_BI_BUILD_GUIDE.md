# Power BI Dashboard Build Guide

## Import
1. Open Power BI Desktop.
2. Get Data → Text/CSV.
3. Select `data/processed/top_companies_clean.csv`.
4. Load the `top_companies_clean` table (rename it to `Companies`).
5. Import theme: View → Themes → Browse for themes → `powerbi/theme_navy_emerald.json`.
6. Create measures from `powerbi/measures.dax`.

## Page 1 — Executive Financial Overview
- KPI cards: Total Companies, Total Revenue, Total Profit, Weighted Profit Margin %, Average Revenue Growth %.
- Clustered bar: Revenue and Profit by Industry (use separate visuals if scale makes profit hard to read).
- Bar chart: Top 10 Companies by Revenue.
- Scatter: Revenue vs Profit; details = Company Name; legend = Industry.
- Slicers: Industry, Headquarters, State Controlled.

## Page 2 — Profitability & Growth
- Treemap: Industry by Total Revenue.
- Scatter: Revenue Growth % vs Profit Margin %; details = Company Name.
- Bar chart: Top 10 companies by Profit.
- Table: Company, Industry, Revenue, Profit, Growth %, Profit Margin %.
- Donut: Profitable vs Loss-making companies.
- Slicers: Industry, Revenue Band, Rank Band.

## Page 3 — Industry & Geographic Intelligence
- Filled map or Azure Maps only if your Power BI tenant permits it; otherwise use a bar chart by Headquarters.
- Ribbon or stacked bar: Company count by Industry and Headquarters (avoid implying time trend; no date field exists).
- Matrix: Industry rows, Headquarters columns, values = company count or revenue.
- Bar: Average revenue growth by Industry.

## Design rules
- Canvas: 16:9.
- Background: #101820; visual panel: #1B2A33; accent: #00B894; secondary accent: #E6B566; text: #F3F6F8.
- Keep number units explicit: ₹ crore.
- Do not add monthly/yearly trend visuals: the source has no date column.
- Do not label revenue growth as CAGR; the source only supplies one growth percentage per company.
- Do not call profit margin net margin unless source accounting definitions establish that.

## Model caveats
This dataset is a 50-company snapshot. It is not transaction-level and has no financial year/date field, balance sheet, cash flow, liabilities, expenses breakdown or audit status. It supports comparative financial analysis, not time-series forecasting, cash-flow analysis, or fraud detection.
