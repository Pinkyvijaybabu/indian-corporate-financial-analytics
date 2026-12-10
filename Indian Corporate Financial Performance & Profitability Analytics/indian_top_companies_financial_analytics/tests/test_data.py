from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed" / "top_companies_clean.csv"

def test_dataset_has_50_companies():
    df = pd.read_csv(DATA)
    assert len(df) == 50

def test_company_names_are_unique():
    df = pd.read_csv(DATA)
    assert df["company_name"].is_unique

def test_revenue_is_positive():
    df = pd.read_csv(DATA)
    assert (df["revenue_inr_crore"] > 0).all()

def test_profit_margin_calculation():
    df = pd.read_csv(DATA)
    expected = df["profit_inr_crore"] / df["revenue_inr_crore"] * 100
    assert (df["profit_margin_pct"] - expected).abs().max() < 1e-8

def test_negative_profit_is_preserved():
    df = pd.read_csv(DATA)
    assert (df["profit_inr_crore"] < 0).any()
