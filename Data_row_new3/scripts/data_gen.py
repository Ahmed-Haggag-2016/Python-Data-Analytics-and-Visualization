#!/usr/bin/env python3
"""
data_gen.py

Generates:
  - ../data/org_hierarchy.csv     (Department → Team → Role → Count)
  - ../data/department_colors.csv (Department → Color mapping)
"""

import numpy as np
import pandas as pd

def generate_org_hierarchy(path="../data/org_hierarchy.csv"):
    np.random.seed(42)
    departments = ["Engineering", "Sales", "Support"]
    records = []

    for dept in departments:
        # 2–3 teams per department
        num_teams = np.random.randint(2, 4)
        teams = [f"{dept[:3].upper()} Team {i+1}" for i in range(num_teams)]

        for team in teams:
            # 2–4 roles per team
            num_roles = np.random.randint(2, 5)
            for r in range(1, num_roles + 1):
                role_name = f"Role {r}"
                headcount = np.random.randint(5, 30)
                records.append((dept, team, role_name, headcount))

    df = pd.DataFrame(records, columns=["Department", "Team", "Role", "Count"])
    df.to_csv(path, index=False)
    print(f"✅ Wrote hierarchy to {path}")

def generate_department_colors(path="../data/department_colors.csv"):
    color_map = {
        "Engineering": "#1f77b4",
        "Sales":       "#2ca02c",
        "Support":     "#d62728"
    }
    df = pd.DataFrame(color_map.items(), columns=["Department", "Color"])
    df.to_csv(path, index=False)
    print(f"✅ Wrote colors to {path}")

if __name__ == "__main__":
    generate_org_hierarchy()
    generate_department_colors()