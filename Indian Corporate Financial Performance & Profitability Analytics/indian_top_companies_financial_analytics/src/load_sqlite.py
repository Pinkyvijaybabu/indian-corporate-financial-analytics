from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "processed" / "top_companies_clean.csv"
DB = ROOT / "data" / "processed" / "company_financials.db"

def load():
    df = pd.read_csv(CSV)
    with sqlite3.connect(DB) as conn:
        df.to_sql("companies", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} rows into {DB}")

if __name__ == "__main__":
    load()
