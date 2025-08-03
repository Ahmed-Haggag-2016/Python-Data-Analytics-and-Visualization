#!/usr/bin/env python3
"""
viz.py
Creates a polished, multi-diagram financial dashboard with
visual containers, cards, and consistent styling.
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def load_data():
    metrics = pd.read_csv("../data/metrics.csv")
    region  = pd.read_csv("../data/region_revenue.csv")
    flows   = pd.read_csv("../data/expense_flows.csv")
    growth  = pd.read_csv("../data/monthly_growth.csv", parse_dates=["month"])
    return metrics, region, flows, growth

def build_dashboard(metrics, region, flows, growth, output="../outputs/dashboard.html"):
    # 1) Choropleth Map
    map_fig = px.choropleth(
        region,
        locations="country",
        locationmode="country names",
        color="revenue",
        color_continuous_scale="Blues",
        labels={"revenue":"Revenue (USD)"}
    )
    map_fig.update_layout(margin=dict(t=20, l=20, r=20, b=20), template="plotly_white")
    map_html = map_fig.to_html(full_html=False, include_plotlyjs='cdn', default_height="450px")

    # 2) Profit Waterfall
    wf = go.Figure(go.Waterfall(
        x=metrics["category"],
        y=metrics["value"],
        measure=metrics["category"].map({
            "Starting Profit":"absolute","Revenue":"relative",
            "COGS":"relative","OPEX":"relative","Taxes":"relative",
            "Net Profit":"total"
        }),
        connector={"line":{"color":"rgba(0,0,0,0.2)"}}
    ))
    wf.update_layout(margin=dict(t=20, l=20, r=20, b=20), template="plotly_white")
    wf_html = wf.to_html(full_html=False, include_plotlyjs=False, default_height="450px")

    # 3) Expense Sankey
    labels = list(pd.unique(flows[["source","target"]].values.ravel()))
    src = flows["source"].apply(lambda x: labels.index(x))
    tgt = flows["target"].apply(lambda x: labels.index(x))
    sankey = go.Figure(go.Sankey(
        node=dict(label=labels, pad=15, thickness=20,
                  line=dict(color="#DADADA", width=0.5)),
        link=dict(source=src, target=tgt, value=flows["value"])
    ))
    sankey.update_layout(margin=dict(t=20, l=20, r=20, b=20), template="plotly_white")
    sankey_html = sankey.to_html(full_html=False, include_plotlyjs=False, default_height="450px")

    # 4) Monthly Growth Heatmap (first 3 months only)
    subset = growth.iloc[:3].dropna(subset=["month"])
    x_labels = subset["month"].dt.strftime("%b '%y").tolist()
    y_labels = growth.columns[1:].tolist()
    z_matrix = subset.drop("month", axis=1).T.values

    hm = go.Figure(go.Heatmap(
        z=z_matrix,
        x=x_labels,
        y=y_labels,
        colorscale="Greens",
        zmin=0, zmax=10,
        colorbar=dict(
            title="<b>Growth %</b>",
            outlinecolor="#DADADA",
            bordercolor="#DADADA",
            borderwidth=1,
            bgcolor="#F5F5F5"
        )
    ))
    hm.update_xaxes(side="top", tickangle=45, automargin=True)
    hm.update_yaxes(automargin=True)
    hm.update_layout(margin=dict(t=20, l=20, r=20, b=20), template="plotly_white")
    hm_html = hm.to_html(full_html=False, include_plotlyjs=False, default_height="450px")

    # Build final HTML with CSS grid, cards, and headers
    html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Financial Performance Dashboard</title>
  <style>
    body {{
      margin: 0; padding: 20px;
      font-family: Arial, sans-serif;
      background-color: #F0F2F5;
    }}
    .dashboard-container {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      grid-auto-rows: auto;
      gap: 20px;
      max-width: 1600px;
      margin: auto;
    }}
    .card {{
      background: #FFFFFF;
      border-radius: 8px;
      box-shadow: 0 2px 12px rgba(0,0,0,0.1);
      padding: 20px;
    }}
    .card-header {{
      font-size: 18px;
      font-weight: bold;
      margin-bottom: 12px;
    }}
    .card:hover {{
      box-shadow: 0 4px 24px rgba(0,0,0,0.15);
    }}
  </style>
</head>
<body>
  <div class="dashboard-container">
    <div class="card">
      <div class="card-header">Global Revenue by Country</div>
      {map_html}
    </div>
    <div class="card">
      <div class="card-header">Profit Breakdown Waterfall</div>
      {wf_html}
    </div>
    <div class="card">
      <div class="card-header">Expense Flow Sankey</div>
      {sankey_html}
    </div>
    <div class="card">
      <div class="card-header">Monthly Growth by Region (First 3 Months)</div>
      {hm_html}
    </div>
  </div>
</body>
</html>
"""
    with open(output, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✅ Dashboard exported to {output}")

if __name__ == "__main__":
    m, r, f, g = load_data()
    build_dashboard(m, r, f, g)