#!/usr/bin/env python3
"""
data_gen.py
"""
import numpy as np
import pandas as pd

np.random.seed(42)

def gen_metrics(path="../data/metrics.csv"):
    # top‐level profit metrics
    rows = [
        ("Starting Profit",    5_000_000),
        ("Revenue",           50_000_000),
        ("COGS",             -20_000_000),
        ("OPEX",             -15_000_000),
        ("Taxes",             -5_000_000),
        ("Net Profit",         10_000_000),
    ]
    df = pd.DataFrame(rows, columns=["category","value"])
    df.to_csv(path, index=False)

def gen_region_revenue(path="../data/region_revenue.csv"):
    # revenue by country for choropleth
    countries = [
        "United States","Canada","United Kingdom","Germany","France",
        "Japan","China","Australia","Brazil","India"
    ]
    revenues = np.random.uniform(5e6, 15e6, len(countries)).round(0)
    df = pd.DataFrame({"country": countries, "revenue": revenues})
    df.to_csv(path, index=False)

def gen_expense_flows(path="../data/expense_flows.csv"):
    # Sankey: source→target→value
    flows = [
        ("Total Expenses","COGS",   20_000_000),
        ("Total Expenses","OPEX",   15_000_000),
        ("Total Expenses","Taxes",   5_000_000),
        ("COGS",          "Materials", 12_000_000),
        ("COGS",          "Labor",      8_000_000),
        ("OPEX",          "Marketing",  6_000_000),
        ("OPEX",          "R&D",        9_000_000),
        ("OPEX",          "Other",      0_000_000),
    ]
    df = pd.DataFrame(flows, columns=["source","target","value"])
    df.to_csv(path, index=False)

def gen_monthly_growth(path="../data/monthly_growth.csv"):
    # monthly revenue growth % per region
    regions = ["Americas","EMEA","APAC"]
    months  = pd.date_range("2023-01-01","2023-12-01",freq="MS")
    data = {"month": months}
    for reg in regions:
        # simulate a sin-wave + noise around 2–8%
        base = 5 + 2*np.sin(np.linspace(0,2*np.pi,len(months)))
        data[reg] = np.clip(base + np.random.normal(scale=1.0, size=len(months)), 0, None).round(1)
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)

def main():
    # ensure data folder exists if running from scripts/
    gen_metrics()
    gen_region_revenue()
    gen_expense_flows()
    gen_monthly_growth()
    print("✅ Synthetic data generated in ../data/")

if __name__=="__main__":
    main()