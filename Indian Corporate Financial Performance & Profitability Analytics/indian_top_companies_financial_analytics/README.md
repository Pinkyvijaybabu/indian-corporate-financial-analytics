# Indian Corporate Financial Performance & Profitability Analytics

An end-to-end data analytics project exploring the financial performance, profitability, revenue growth and industry distribution of 50 major Indian companies using Python, SQL and Power BI.

## Project Overview

This project analyses corporate financial data to identify business performance patterns, compare industry-level profitability, evaluate revenue growth and identify loss-making companies.

The objective is to transform raw company data into meaningful business insights using data cleaning, exploratory data analysis, SQL querying and interactive business intelligence dashboards.

**Project Status:** Python and SQL completed | Power BI dashboard in progress.

## Business Objectives

- Analyse revenue and profit across Indian companies.
- Identify the highest-revenue and highest-profit companies.
- Compare financial performance across industries.
- Evaluate company-level revenue growth.
- Identify loss-making companies.
- Examine headquarters distribution.
- Analyse profitability patterns to support business decision-making.

## Technology Stack

| Category | Tools |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib |
| Database | SQLite |
| Query Language | SQL |
| Business Intelligence | Microsoft Power BI |
| Development | VS Code, Git, GitHub |
| Testing | Pytest |

## Dataset Overview

The project uses a dataset containing 50 Indian companies.

| Dataset Attribute | Count |
|---|---:|
| Companies | 50 |
| Industries | 15 |
| Headquarters locations | 11 |
| Profitable companies | 43 |
| Loss-making companies | 7 |

### Key Dataset Columns

- Company name
- Industry
- Revenue (INR Crore)
- Revenue growth (%)
- Profit (INR Crore)
- Profit margin (%)
- Headquarters
- State-controlled status
- Profitability status
- Revenue band
- Rank band

## Project Workflow

### 1. Data Cleaning and Preprocessing — Python

- Loaded and inspected the raw dataset.
- Cleaned and standardized company financial data.
- Handled missing values.
- Prepared numeric columns for analysis.
- Generated a structured cleaned dataset.

### 2. Exploratory Data Analysis — Python

Performed exploratory analysis to identify:

- Top 10 companies by revenue.
- Top 10 companies by profit.
- Revenue distribution across industries.
- Weighted profit margin by industry.
- Revenue growth distribution.
- Revenue versus profit relationships.
- Profitable versus loss-making companies.

### 3. SQL Analysis — SQLite

Created a SQLite database and performed business-oriented SQL analysis.

Key analyses include:

- Overall financial performance.
- Industry-level revenue and profitability.
- Top revenue-generating companies.
- Loss-making company identification.
- Revenue growth ranking.
- Headquarters-wise company distribution.
- High-revenue companies with below-average profit margins.

### 4. Data Visualization — Python

Generated analytical charts using Matplotlib:

- Top 10 companies by revenue.
- Top 10 companies by profit.
- Revenue by industry.
- Weighted profit margin by industry.
- Revenue growth distribution.
- Revenue versus profit.
- Profitability distribution.

### 5. Power BI Dashboard — In Progress

Planned interactive dashboard pages:

- Executive Financial Overview
- Industry Performance Analysis
- Company Performance Intelligence
- Profitability and Risk Analysis

Planned features include KPI cards, slicers, interactive charts, cross-filtering, drill-through and custom tooltips.

## Key Business Insights

Based on the supplied dataset:

| Business Metric | Finding |
|---|---:|
| Total companies | 50 |
| Total reported revenue | ₹5,182,631 crore |
| Total reported profit | ₹323,319 crore |
| Average revenue growth | 14.18% |
| Overall weighted profit margin | 6.24% |
| Profitable companies | 43 |
| Loss-making companies | 7 |

### Important Findings

1. **Revenue leadership:** Indian Oil Corporation recorded the highest revenue in the dataset at ₹424,321 crore.
2. **Profit leadership:** Reliance Industries Limited recorded the highest profit at ₹36,075 crore.
3. **Industry concentration:** Oil and Gas recorded the highest combined revenue at ₹1,870,953 crore.
4. **Profitability concerns:** Seven companies reported negative profits.
5. **Industry comparison:** Consumer Goods and Financials recorded relatively high weighted profit margins in this dataset.

## Repository Structure

```text
indian-corporate-financial-analytics/
│
├── data/
│   ├── raw/
│   │   └── top_companies_raw.csv
│   │
│   └── processed/
│       ├── top_companies_clean.csv
│       ├── industry_summary.csv
│       └── company_financials.db
│
├── src/
│   ├── clean_data.py
│   ├── analyze.py
│   ├── load_sqlite.py
│   └── eda.py
│
├── sql/
│   ├── 01_create_tables.sql
│   └── 02_analysis_queries.sql
│
├── tests/
│   └── test_data.py
│
├── reports/
│   ├── figures/
│   ├── key_metrics.json
│   └── data_quality_report.json
│
├── powerbi/
│   ├── measures.dax
│   └── theme_navy_emerald.json
│
├── docs/
│   └── POWER_BI_BUILD_GUIDE.md
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## How to Run the Project

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/indian-corporate-financial-analytics.git
```

### Step 2: Navigate to the project directory

```bash
cd indian-corporate-financial-analytics
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run data cleaning

```bash
python src/clean_data.py
```

### Step 6: Run financial analysis

```bash
python src/analyze.py
```

### Step 7: Generate EDA visualizations

```bash
python src/eda.py
```

### Step 8: Load data into SQLite

```bash
python src/load_sqlite.py
```

### Step 9: Run tests

```bash
python -m pytest -q
```

## Testing

The project includes automated tests using Pytest.

**Latest test result: 5 passed.**

## Project Limitations

- The dataset contains a snapshot of company financial information, not historical financial records.
- No year-wise data is available for time-series analysis.
- The dataset does not include complete balance sheets or cash flow statements.
- Revenue growth period definitions are not provided.
- Missing state-controlled values are treated as unspecified rather than automatically classified as No.
- Financial findings are based on the supplied dataset and have not been independently audited.

## Future Enhancements

- Complete the interactive Power BI dashboard.
- Add advanced DAX measures.
- Develop company-level drill-through analysis.
- Add interactive industry comparisons.
- Improve financial performance reporting and dashboard documentation.

## Author

**Data Analytics Portfolio Project**

Skills demonstrated: Python, SQL, SQLite, Data Cleaning, Exploratory Data Analysis, Data Visualization, Business Intelligence and Power BI.

---

*This project was developed for practical business analytics and portfolio demonstration purposes.*