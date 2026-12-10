-- SQLite-compatible schema for the cleaned company dataset
CREATE TABLE IF NOT EXISTS companies (
    rank INTEGER PRIMARY KEY,
    company_name TEXT NOT NULL,
    industry TEXT NOT NULL,
    revenue_inr_crore REAL NOT NULL,
    revenue_growth_pct REAL,
    profit_inr_crore REAL NOT NULL,
    profit_margin_pct REAL,
    headquarters TEXT,
    state_controlled TEXT,
    profitability_status TEXT,
    revenue_band TEXT,
    rank_band TEXT
);
