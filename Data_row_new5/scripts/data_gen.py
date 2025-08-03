#!/usr/bin/env python3
"""
data_gen.py

Generates synthetic CSVs in ../data/ for a U.S. sales dashboard:
  - metrics.csv
  - state_sales.csv       (all 50 states, no NaNs)
  - monthly_sales.csv
  - category_region_sales.csv
"""

import numpy as np
import pandas as pd

def gen_metrics(path="../data/metrics.csv"):
    rows = [
        ("Total Revenue",   120_000_000,  5.2,  "", "$"),
        ("Avg Order Value",          75, -1.3, "$", ""),
        ("Total Orders",   1_600_000,    2.8,  "", ""),
        ("Profit Margin",         22.5,  0.5,  "", "%"),
    ]
    df = pd.DataFrame(rows, columns=["metric","value","delta","prefix","suffix"])
    df.to_csv(path, index=False)
    print(f"✅ Wrote {path}")

def gen_state_sales(path="../data/state_sales.csv"):
    # all 50 US states, no NaNs
    states = [
        ("AL","Alabama"),("AK","Alaska"),("AZ","Arizona"),("AR","Arkansas"),
        ("CA","California"),("CO","Colorado"),("CT","Connecticut"),
        ("DE","Delaware"),("FL","Florida"),("GA","Georgia"),
        ("HI","Hawaii"),("ID","Idaho"),("IL","Illinois"),("IN","Indiana"),
        ("IA","Iowa"),("KS","Kansas"),("KY","Kentucky"),("LA","Louisiana"),
        ("ME","Maine"),("MD","Maryland"),("MA","Massachusetts"),
        ("MI","Michigan"),("MN","Minnesota"),("MS","Mississippi"),
        ("MO","Missouri"),("MT","Montana"),("NE","Nebraska"),
        ("NV","Nevada"),("NH","New Hampshire"),("NJ","New Jersey"),
        ("NM","New Mexico"),("NY","New York"),("NC","North Carolina"),
        ("ND","North Dakota"),("OH","Ohio"),("OK","Oklahoma"),
        ("OR","Oregon"),("PA","Pennsylvania"),("RI","Rhode Island"),
        ("SC","South Carolina"),("SD","South Dakota"),("TN","Tennessee"),
        ("TX","Texas"),("UT","Utah"),("VT","Vermont"),("VA","Virginia"),
        ("WA","Washington"),("WV","West Virginia"),("WI","Wisconsin"),
        ("WY","Wyoming")
    ]
    codes, names = zip(*states)
    np.random.seed(0)
    sales = np.random.uniform(5e6, 50e6, len(codes)).round(0)
    df = pd.DataFrame({
        "state_code": codes,
        "state":      names,
        "sales":      sales
    })
    df.to_csv(path, index=False)
    print(f"✅ Wrote {path}")

def gen_monthly_sales(path="../data/monthly_sales.csv"):
    dates = pd.date_range("2022-01-01", "2022-12-01", freq="MS")
    base  = np.linspace(8e6, 15e6, len(dates))
    noise = np.random.normal(0, 1e6, len(dates))
    df = pd.DataFrame({
        "month": dates,
        "sales": (base + noise).round(0)
    })
    df.to_csv(path, index=False)
    print(f"✅ Wrote {path}")

def gen_category_region(path="../data/category_region_sales.csv"):
    np.random.seed(1)
    regions    = ["West", "South", "Northeast", "Midwest"]
    categories = ["Electronics", "Home & Garden", "Clothing"]
    rows = []
    for reg in regions:
        for cat in categories:
            val = int(np.round(np.random.uniform(5e6, 15e6)))
            rows.append((reg, cat, val))
    df = pd.DataFrame(rows, columns=["region","category","sales"])
    df.to_csv(path, index=False)
    print(f"✅ Wrote {path}")

if __name__ == "__main__":
    gen_metrics()
    gen_state_sales()
    gen_monthly_sales()
    gen_category_region()