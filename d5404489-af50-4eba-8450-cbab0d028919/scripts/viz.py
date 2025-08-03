import os
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# --- Setup paths ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, '..', 'data')
OUTPUT_DIR = os.path.join(BASE_DIR, '..', 'outputs')
os.makedirs(OUTPUT_DIR, exist_ok=True)

# --- Load Data ---
composition_df = pd.read_csv(os.path.join(DATA_DIR, 'force_composition.csv'))
army_map_df = pd.read_csv(os.path.join(DATA_DIR, 'army_size_map.csv'))
budget_df = pd.read_csv(os.path.join(DATA_DIR, 'budget_allocation.csv'))
sunburst_df = pd.read_csv(os.path.join(DATA_DIR, 'sunburst_force_hierarchy.csv'))

# --- 1. Choropleth Map ---
map_fig = px.choropleth(
    army_map_df,
    locations='Country',
    locationmode='country names',
    color='Army_Size',
    color_continuous_scale='Reds',
    labels={'Army_Size': 'Troops'}
)
map_trace = map_fig.data[0]

# --- 2. Sankey Diagram ---
labels = budget_df['Force_Type'].tolist()
values = budget_df['Budget_USD_Billions'].tolist()
sankey_trace = go.Sankey(
    node=dict(
        pad=15,
        thickness=20,
        line=dict(color="black", width=0.5),
        label=labels,
        color="lightblue"
    ),
    link=dict(
        source=[0]*len(labels),
        target=list(range(len(labels))),
        value=values
    )
)

# --- 3. Enhanced Sunburst Chart ---
sunburst_fig = px.sunburst(
    sunburst_df,
    path=['Force_Type', 'Unit_Type', 'Country'],
    values='Count',
    maxdepth=-1,  # show full depth
    color='Force_Type',
    color_discrete_map={'Air': '#1f77b4', 'Navy': '#2ca02c', 'Ground': '#d62728'}
)
sunburst_trace = sunburst_fig.data[0]
sunburst_trace.domain = dict(x=[0, 1], y=[0, 1])  # occupy full subplot space

# --- Create 3-row Subplot Layout ---
fig = make_subplots(
    rows=3, cols=1,
    specs=[
        [{"type": "choropleth"}],
        [{"type": "domain"}],
        [{"type": "domain"}]
    ],
    subplot_titles=[
        "<b>Army Size by Country</b>",
        "<b>Military Budget Allocation</b>",
        "<b>Military Unit Hierarchy</b>"
    ],
    vertical_spacing=0.12
)

fig.add_trace(map_trace, row=1, col=1)
fig.add_trace(sankey_trace, row=2, col=1)
fig.add_trace(sunburst_trace, row=3, col=1)

# --- Layout Styling ---
fig.update_layout(
    height=1300,
    width=1000,
    title="<b>Global Military Forces Dashboard</b>",
    title_font=dict(size=22, family='Arial'),
    font=dict(family='Arial', size=12, color='#333'),
    paper_bgcolor='#F9F9F9',
    plot_bgcolor='#FFFFFF',
    margin=dict(t=80, b=40, l=40, r=40)
)

# --- Export ---
fig.write_html(
    os.path.join(OUTPUT_DIR, 'dashboard.html'),
    include_plotlyjs='cdn',
    full_html=True
)
fig.write_image(os.path.join(OUTPUT_DIR, 'screenshot.png'))

print("✅ Zoomed Sunburst dashboard exported to /outputs/Dashboard.html and screenshot.png")