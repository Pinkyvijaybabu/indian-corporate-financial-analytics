from pathlib import Path
import pandas as pd
import json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed" / "top_companies_clean.csv"
REPORTS = ROOT / "reports"

def run_analysis():
    df = pd.read_csv(DATA)
    industry = df.groupby("industry").agg(
        company_count=("company_name","count"),
        total_revenue_inr_crore=("revenue_inr_crore","sum"),
        total_profit_inr_crore=("profit_inr_crore","sum"),
        avg_revenue_growth_pct=("revenue_growth_pct","mean"),
        avg_profit_margin_pct=("profit_margin_pct","mean"),
        loss_making_companies=("profitability_status", lambda s:(s=="Loss-making").sum())
    ).reset_index()
    industry.to_csv(DATA.parent / "industry_summary.csv", index=False)
    kpis = {
        "companies": int(len(df)),
        "industries": int(df.industry.nunique()),
        "total_revenue_inr_crore": round(float(df.revenue_inr_crore.sum()),2),
        "total_profit_inr_crore": round(float(df.profit_inr_crore.sum()),2),
        "average_revenue_growth_pct": round(float(df.revenue_growth_pct.mean()),2),
        "overall_profit_margin_pct": round(float(df.profit_inr_crore.sum()/df.revenue_inr_crore.sum()*100),2),
        "loss_making_companies": int((df.profit_inr_crore < 0).sum())
    }
    REPORTS.mkdir(exist_ok=True)
    (REPORTS/"key_metrics.json").write_text(json.dumps(kpis, indent=2))
    print(json.dumps(kpis, indent=2))
    return industry, kpis

if __name__ == "__main__":
    run_analysis()
