
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "top_companies_clean.csv"
OUTPUT_DIR = BASE_DIR / "reports" / "figures"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_FILE)

# Exact column names from the cleaned dataset
numeric_columns = [
    "revenue_inr_crore",
    "revenue_growth_pct",
    "profit_inr_crore",
    "profit_margin_pct"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 1. Top 10 companies by revenue
top_revenue = df.nlargest(10, "revenue_inr_crore")

plt.figure(figsize=(12, 6))
plt.barh(top_revenue["company_name"], top_revenue["revenue_inr_crore"])
plt.xlabel("Revenue (₹ Crore)")
plt.title("Top 10 Companies by Revenue")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_revenue.png", dpi=300)
plt.close()

# 2. Top 10 companies by profit
top_profit = df.nlargest(10, "profit_inr_crore")

plt.figure(figsize=(12, 6))
plt.barh(top_profit["company_name"], top_profit["profit_inr_crore"])
plt.xlabel("Profit (₹ Crore)")
plt.title("Top 10 Companies by Profit")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_profit.png", dpi=300)
plt.close()

# 3. Revenue by industry
industry_revenue = (
    df.groupby("industry")["revenue_inr_crore"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))
industry_revenue.plot(kind="bar")
plt.ylabel("Revenue (₹ Crore)")
plt.title("Revenue by Industry")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "industry_revenue.png", dpi=300)
plt.close()

# 4. Weighted profit margin by industry
industry_margin = (
    df.groupby("industry")
    .apply(
        lambda group: (
            group["profit_inr_crore"].sum()
            / group["revenue_inr_crore"].sum()
        ) * 100,
        include_groups=False
    )
    .sort_values(ascending=False)
)

plt.figure(figsize=(12, 7))
industry_margin.plot(kind="bar")
plt.ylabel("Weighted Profit Margin (%)")
plt.title("Weighted Profit Margin by Industry")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "industry_profit_margin.png", dpi=300)
plt.close()

# 5. Revenue growth distribution
plt.figure(figsize=(10, 6))
df["revenue_growth_pct"].dropna().plot(
    kind="hist", bins=10, edgecolor="black"
)
plt.xlabel("Revenue Growth (%)")
plt.title("Distribution of Revenue Growth")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "revenue_growth_distribution.png", dpi=300)
plt.close()

# 6. Revenue vs profit
plt.figure(figsize=(10, 6))
plt.scatter(df["revenue_inr_crore"], df["profit_inr_crore"])
plt.xlabel("Revenue (₹ Crore)")
plt.ylabel("Profit (₹ Crore)")
plt.title("Revenue vs Profit")
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "revenue_vs_profit.png", dpi=300)
plt.close()

# 7. Profitability status distribution
status_counts = df["profitability_status"].value_counts()

plt.figure(figsize=(8, 6))
status_counts.plot(kind="bar")
plt.xlabel("Profitability Status")
plt.ylabel("Number of Companies")
plt.title("Company Profitability Distribution")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "profitability_distribution.png", dpi=300)
plt.close()

# Print analysis results
print("=" * 55)
print("INDIAN CORPORATE FINANCIAL PERFORMANCE - EDA")
print("=" * 55)

print(f"\nTotal companies analysed: {len(df)}")
print(f"Industries covered: {df['industry'].nunique()}")
print(f"Headquarters represented: {df['headquarters'].nunique()}")

print("\nTOP 5 COMPANIES BY REVENUE")
print(
    top_revenue[["company_name", "revenue_inr_crore"]]
    .head(5).to_string(index=False)
)

print("\nTOP 5 COMPANIES BY PROFIT")
print(
    top_profit[["company_name", "profit_inr_crore"]]
    .head(5).to_string(index=False)
)

print("\nREVENUE BY INDUSTRY")
print(industry_revenue.to_string())

print("\nPROFITABILITY STATUS")
print(status_counts.to_string())

print("\nLOSS-MAKING COMPANIES")
print(
    df[df["profit_inr_crore"] < 0][
        ["company_name", "profit_inr_crore"]
    ].to_string(index=False)
)

print("\nEDA COMPLETED SUCCESSFULLY")
print(f"Charts saved in: {OUTPUT_DIR}")
