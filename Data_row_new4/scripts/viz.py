#!/usr/bin/env python3
"""
viz.py

Reads the product‐sales and color CSVs, builds an interactive Sunburst chart,
and writes a standalone HTML dashboard to ../outputs/dashboard.html.
"""

import pandas as pd
import plotly.express as px

def load_data():
    sales  = pd.read_csv("../data/product_sales.csv")
    colors = pd.read_csv("../data/category_colors.csv")
    return sales, colors

def build_sunburst(sales, colors, output="../outputs/dashboard.html"):
    # Map Category → Color
    color_map = dict(zip(colors["Category"], colors["Color"]))

    # Sunburst chart
    fig = px.sunburst(
        sales,
        path=["Category", "Subcategory", "Product"],
        values="Sales",
        color="Category",
        color_discrete_map=color_map,
        hover_data=["Sales"]
    )
    fig.update_traces(
        branchvalues="total",
        textinfo="label+percent entry",
        insidetextorientation="radial"
    )
    fig.update_layout(
        margin=dict(t=20, l=20, r=20, b=20),
        uniformtext=dict(minsize=12, mode="hide"),
        template="plotly_white"
    )

    # Convert to HTML snippet
    sunburst_html = fig.to_html(
        full_html=False,
        include_plotlyjs="cdn",
        default_height="700px"
    )

    # Wrap in a card container
    html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Product Sales Sunburst Dashboard</title>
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
    <div class="card-header">Product Sales Hierarchy</div>
    {sunburst_html}
  </div>
</body>
</html>
"""

    with open(output, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✅ Sunburst chart written to {output}")

if __name__ == "__main__":
    sales_df, color_df = load_data()
    build_sunburst(sales_df, color_df)