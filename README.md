# Indian Corporate Financial Performance & Profitability Analytics

An end-to-end data analytics project that evaluates the financial performance, profitability, revenue growth and industry-level performance of 50 leading Indian companies using Python, SQL and Power BI.

## Project Overview

Understanding corporate financial performance is essential for identifying profitable businesses, evaluating industry performance and making data-driven business decisions.

This project analyzes financial data from 50 Indian companies across 15 industries and 11 headquarters locations. It combines Python-based data cleaning, exploratory data analysis, SQL querying and interactive Power BI dashboards to generate meaningful business insights.

## Business Objectives

- Analyze revenue and profit across Indian companies.
- Identify the highest-performing and loss-making companies.
- Compare financial performance across industries.
- Evaluate revenue growth and profit margins.
- Examine company concentration across headquarters locations.
- Compare state-controlled and private companies where classification is available.
- Present actionable insights through interactive dashboards.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Database | SQLite |
| Query Language | SQL |
| Business Intelligence | Power BI |
| Data Testing | Pytest |
| Development | VS Code, Git, GitHub |

## Project Architecture

```text
indian-corporate-financial-analytics/
│
├── data/
│   ├── raw/
│   │   └── top_companies_raw.csv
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
├── reports/
│   ├── figures/
│   ├── key_metrics.json
│   └── data_quality_report.json
│
├── tests/
│   └── test_data.py
│
├── powerbi/
│   ├── measures.dax
│   └── theme_navy_emerald.json
│
├── docs/
│   └── POWER_BI_BUILD_GUIDE.md
│
├── Indian_Corporate_Financial_Analytics.pbix
├── requirements.txt
├── README.md
└── .gitignore
```

## Data Overview

The dataset contains 50 companies with the following analytical dimensions:

- Company name and ranking
- Industry classification
- Revenue (INR crore)
- Revenue growth percentage
- Profit (INR crore)
- Profit margin percentage
- Headquarters location
- State-controlled classification
- Profitability status
- Revenue and ranking categories

**Dataset coverage**

| Metric | Value |
|---|---:|
| Companies | 50 |
| Industries | 15 |
| Headquarters locations | 11 |
| Profitable companies | 43 |
| Loss-making companies | 7 |

## Key Business Findings

The following results were identified during the analysis:

| KPI | Result |
|---|---:|
| Total Revenue | ₹5,182,631 crore |
| Total Profit | ₹323,319 crore |
| Weighted Profit Margin | 6.24% |
| Average Revenue Growth | 14.18% |
| Profitable Companies | 43 |
| Loss-making Companies | 7 |

### Additional Insights

- Indian Oil Corporation recorded the highest revenue in the analyzed dataset.
- Reliance Industries Limited recorded the highest profit.
- Oil and Gas contributed the largest industry-level revenue.
- Seven companies were classified as loss-making.
- Mumbai had the highest company concentration in the dataset, with 25 companies.

## Python Analysis

Python was used to perform:

1. Data loading and inspection.
2. Data cleaning and preprocessing.
3. Missing-value analysis.
4. Data validation.
5. Financial KPI calculations.
6. Company-level and industry-level analysis.
7. Exploratory data visualization.
8. Exporting processed datasets and analytical reports.

## SQL Analysis

SQLite was used to store and query the processed financial dataset.

SQL analysis covers:

- Company financial performance.
- Revenue and profit rankings.
- Industry-level aggregations.
- Profitability comparisons.
- Revenue growth analysis.
- Loss-making company identification.

## Power BI Dashboard

An interactive three-page dashboard was developed to communicate the financial analysis.

### Page 1 — Executive Financial Overview

- Total Revenue
- Total Profit
- Weighted Profit Margin
- Average Revenue Growth
- Revenue by Industry
- Company Profitability Distribution
- Revenue Share by Industry
- Company Financial Performance table

### Page 2 — Industry Intelligence & Benchmarking

- Average Profit by Industry
- Industry revenue growth analysis
- Industry profitability comparison
- Industry concentration
- Industry performance ranking

### Page 3 — Company Benchmarking & Risk Analysis

- Company Revenue Growth Ranking
- Top-performing company comparisons
- Profit Margin vs Revenue Growth
- Loss-making company analysis
- Headquarters-wise company analysis
- State-controlled vs private company comparison

The dashboard includes interactive filtering and consistent visual styling.

## Data Quality & Testing

The project includes:

- Data quality reporting.
- Missing-value checks.
- Data validation.
- Automated tests using Pytest.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Pinkyvijaybabu/indian-corporate-financial-analytics.git
```

### 2. Navigate into the project

```bash
cd indian-corporate-financial-analytics
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the analysis scripts

```bash
python src/clean_data.py
python src/analyze.py
python src/load_sqlite.py
python src/eda.py
```

### 7. Run automated tests

```bash
python -m pytest tests/ -v
```

### 8. Open the Power BI dashboard

Open `Indian_Corporate_Financial_Analytics.pbix` using Power BI Desktop.

## Business Value

This project demonstrates how raw financial data can be transformed into structured analytical datasets, queried using SQL and presented through business intelligence dashboards.

It demonstrates practical skills in:

- Data cleaning and preprocessing.
- Exploratory data analysis.
- Python programming.
- SQL database management.
- Business KPI development.
- Financial and profitability analysis.
- Data visualization.
- Interactive Power BI reporting.
- Data validation and testing.

## Project Limitations

- The analysis covers a snapshot of 50 companies, not historical financial statements.
- The dataset does not contain a complete breakdown of assets, liabilities, cash flows or expenses.
- Revenue growth period definitions are not available in the dataset.
- Missing state-controlled classifications are treated as unspecified rather than assumed to be private.
- The project does not implement financial forecasting or predictive risk modelling.

## Future Enhancements

- Integrate cloud storage using AWS S3 or Azure Data Lake.
- Build automated ETL pipelines.
- Implement scheduled data refresh.
- Integrate larger financial datasets.
- Develop predictive financial analytics.
- Deploy dashboards for wider business access.

## Author

**Pinky Vijaybabu**

BE Computer Science and Engineering

**Areas of Interest:** Data Analytics | Business Intelligence | Python | SQL | Power BI | Data Engineering

---

*This project was developed as a practical demonstration of end-to-end data analytics and business intelligence capabilities.*
