#!/usr/bin/env python3
"""
viz.py

Reads the hierarchy and color‐map CSVs, builds an Icicle chart,
and writes a standalone HTML dashboard to ../outputs/dashboard.html.
"""

import pandas as pd
import plotly.express as px

def load_data():
    org    = pd.read_csv("../data/org_hierarchy.csv")
    colors = pd.read_csv("../data/department_colors.csv")
    return org, colors

def build_icicle(org, colors, output="../outputs/dashboard.html"):
    # Color map by Department
    color_map = dict(zip(colors["Department"], colors["Color"]))

    # Icicle chart
    fig = px.icicle(
        org,
        path=["Department", "Team", "Role"],
        values="Count",
        color="Department",
        color_discrete_map=color_map
    )
    fig.update_traces(
        root_color="#FFFFFF",
        tiling=dict(orientation="v"),
        textinfo="label+value+percent entry"
    )
    fig.update_layout(margin=dict(t=50, l=25, r=25, b=25),
                      uniformtext=dict(minsize=10, mode="hide"))

    # HTML snippet
    icicle_html = fig.to_html(full_html=False,
                               include_plotlyjs="cdn",
                               default_height="600px")

    # Card‐style wrapper
    html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Organizational Icicle Chart Dashboard</title>
  <style>
    body {{
      margin: 0; padding: 20px;
      font-family: Arial, sans-serif;
      background-color: #F0F2F5;
    }}
    .card {{
      max-width: 1000px;
      margin: auto;
      background: #FFFFFF;
      border-radius: 8px;
      box-shadow: 0 2px 12px rgba(0,0,0,0.1);
      padding: 20px;
    }}
    .card-header {{
      font-size: 24px;
      font-weight: bold;
      margin-bottom: 16px;
      text-align: center;
    }}
  </style>
</head>
<body>
  <div class="card">
    <div class="card-header">Organizational Hierarchy: Dept → Team → Role</div>
    {icicle_html}
  </div>
</body>
</html>
"""

    with open(output, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"✅ Dashboard exported to {output}")

if __name__ == "__main__":
    org_df, color_df = load_data()
    build_icicle(org_df, color_df)