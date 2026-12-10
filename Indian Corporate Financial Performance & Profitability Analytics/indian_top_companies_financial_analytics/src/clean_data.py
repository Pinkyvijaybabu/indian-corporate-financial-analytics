from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "top_companies_raw.csv"
OUT = ROOT / "data" / "processed" / "top_companies_clean.csv"

def clean_dataset():
    df = pd.read_csv(RAW)
    df.columns = ["rank","company_name","industry","revenue_inr_crore",
                  "revenue_growth_raw","profit_inr_crore_raw",
                  "headquarters","state_controlled_raw"]
    df["revenue_inr_crore"] = pd.to_numeric(df["revenue_inr_crore"], errors="coerce")
    df["revenue_growth_pct"] = pd.to_numeric(
        df["revenue_growth_raw"].astype(str).str.replace("%","",regex=False).str.strip(),
        errors="coerce")
    profit = (df["profit_inr_crore_raw"].astype(str)
              .str.replace(",","",regex=False).str.replace("−","-",regex=False)
              .str.replace("–","-",regex=False).str.strip())
    df["profit_inr_crore"] = pd.to_numeric(profit, errors="coerce")
    df["state_controlled"] = df["state_controlled_raw"].map({"Yes":"Yes"}).fillna("Not specified")
    df["profit_margin_pct"] = df["profit_inr_crore"] / df["revenue_inr_crore"] * 100
    df["profitability_status"] = np.where(df["profit_inr_crore"] < 0, "Loss-making", "Profitable")
    df["revenue_band"] = pd.cut(df["revenue_inr_crore"],
        [-np.inf,50000,100000,200000,np.inf],
        labels=["Below ₹50k Cr","₹50k–₹100k Cr","₹100k–₹200k Cr","Above ₹200k Cr"])
    df["rank_band"] = pd.cut(df["rank"], [0,10,25,50],
        labels=["Top 10","11–25","26–50"])
    cols = ["rank","company_name","industry","revenue_inr_crore","revenue_growth_pct",
            "profit_inr_crore","profit_margin_pct","headquarters","state_controlled",
            "profitability_status","revenue_band","rank_band"]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df[cols].to_csv(OUT, index=False)
    print(f"Saved {len(df)} rows to {OUT}")
    return df[cols]

if __name__ == "__main__":
    clean_dataset()
