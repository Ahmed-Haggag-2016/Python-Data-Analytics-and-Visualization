#!/usr/bin/env python3
"""
viz.py

Loads ../data/*.csv and builds an interactive geographic dashboard.
Writes the final HTML to ../outputs/dashboard.html.
"""

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

def load_data():
    metrics     = pd.read_csv("../data/metrics.csv")
    state_sales = pd.read_csv("../data/state_sales.csv")
    monthly     = pd.read_csv("../data/monthly_sales.csv", parse_dates=["month"])
    cat_region  = pd.read_csv("../data/category_region_sales.csv")
    return metrics, state_sales, monthly, cat_region

def build_dashboard(metrics, state_sales, monthly, cat_region):
    # 1) KPI cards
    indicators = []
    for idx, row in metrics.iterrows():
        ref = row["value"] - row["delta"]
        fig = go.Figure(go.Indicator(
            mode="number+delta",
            value=row["value"],
            delta={"reference": ref, "valueformat":".1f", "position":"right"},
            number={"prefix": row["prefix"], "suffix": row["suffix"], "font": {"size":32}},
            title={"text": f"<b>{row['metric']}</b>", "font": {"size":14}}
        ))
        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(t=10, b=10, l=10, r=10),
            height=150
        )
        indicators.append(fig)

    # 2) Choropleth map
    map_fig = px.choropleth(
        state_sales,
        locations="state_code",
        locationmode="USA-states",
        color="sales",
        scope="usa",
        color_continuous_scale="Blues",
        labels={"sales":"Sales ($)"}
    ).update_layout(margin=dict(t=20, l=20, r=20, b=20), height=400)

    # 3) Top-10 states bar chart
    top10 = state_sales.nlargest(10, "sales")
    bar_fig = px.bar(
        top10,
        y="state",
        x="sales",
        orientation="h",
        color="sales",
        color_continuous_scale="Teal",
        labels={"state":"State", "sales":"Sales ($)"}
    ).update_layout(
        margin=dict(t=40, l=60, r=20, b=20),
        height=400,
        yaxis=dict(dtick=1),
        showlegend=False
    )

    # 4) Monthly revenue trend
    line_fig = px.line(
        monthly,
        x="month",
        y="sales",
        markers=True,
        labels={"month":"Month", "sales":"Sales ($)"}
    ).update_layout(
        margin=dict(t=40, l=60, r=20, b=20),
        height=400,
        xaxis=dict(tickformat="%b '%y", tickangle=45, automargin=True)
    )

    # 5) Category × region heatmap
    pivot = cat_region.pivot(index="region", columns="category", values="sales")
    heatmap = go.Figure(go.Heatmap(
        z=pivot.values,
        x=pivot.columns,
        y=pivot.index,
        colorscale="Oranges",
        colorbar=dict(
            title="<b>Sales ($)</b>",
            outlinecolor="#DDD",
            bordercolor="#DDD"
        )
    )).update_layout(margin=dict(t=40, l=60, r=20, b=20), height=400)

    # Convert each plot to HTML snippet
    kpi_htmls = []
    for i, fig in enumerate(indicators):
        kpi_htmls.append(
            fig.to_html(
                full_html=False,
                include_plotlyjs=("cdn" if i == 0 else False),
                default_height="150px"
            )
        )
    map_html  = map_fig.to_html(full_html=False, include_plotlyjs=False, default_height="400px")
    bar_html  = bar_fig.to_html(full_html=False, include_plotlyjs=False, default_height="400px")
    line_html = line_fig.to_html(full_html=False, include_plotlyjs=False, default_height="400px")
    hm_html   = heatmap.to_html(full_html=False, include_plotlyjs=False, default_height="400px")

    # Build final HTML
    html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <title>Geographic Sales Dashboard</title>
  <style>
    body {{
      margin: 0; padding: 20px;
      font-family: Arial, sans-serif;
      background-color: #F0F2F5;
    }}
    .kpi-container {{
      display: grid; grid-template-columns: repeat(4, 1fr);
      gap: 20px; margin-bottom: 20px;
    }}
    .dashboard-container {{
      display: grid; grid-template-columns: 1fr 1fr;
      gap: 20px;
    }}
    .card {{
      background: #FFF;
      border-radius: 8px;
      box-shadow: 0 2px 12px rgba(0,0,0,0.1);
      padding: 20px;
    }}
    .card:hover {{
      box-shadow: 0 4px 24px rgba(0,0,0,0.15);
    }}
    .card-header {{
      font-size: 18px;
      font-weight: bold;
      margin-bottom: 12px;
      text-align: center;
    }}
  </style>
</head>
<body>
  <div class="kpi-container">
    {''.join(f'<div class="card">{snippet}</div>' for snippet in kpi_htmls)}
  </div>
  <div class="dashboard-container">
    <div class="card"><div class="card-header">Sales by State</div>{map_html}</div>
    <div class="card"><div class="card-header">Top 10 States by Revenue</div>{bar_html}</div>
    <div class="card"><div class="card-header">Monthly Revenue Trend</div>{line_html}</div>
    <div class="card"><div class="card-header">Category Sales by Region</div>{hm_html}</div>
  </div>
</body>
</html>
"""
    # Write the dashboard HTML
    with open("../outputs/dashboard.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("✅ Dashboard exported to ../outputs/dashboard.html")

if __name__ == "__main__":
    metrics, state_sales, monthly, cat_region = load_data()
    build_dashboard(metrics, state_sales, monthly, cat_region)