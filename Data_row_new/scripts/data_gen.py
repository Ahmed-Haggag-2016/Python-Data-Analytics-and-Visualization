import pandas as pd
import numpy as np

# --- Seed ---
np.random.seed(42)

# --- Countries & Force Types ---
countries = ['USA', 'China', 'Russia', 'India', 'UK', 'France', 'Germany', 'Brazil', 'Japan', 'South Korea']
force_types = ['Air', 'Navy', 'Ground']

# --- 1. Force Composition ---
comp_data = []
for country in countries:
    comp_data.append([
        country,
        np.random.randint(500, 3000),        # Air
        np.random.randint(100, 1000),        # Navy
        np.random.randint(100000, 1200000)   # Ground
    ])
comp_df = pd.DataFrame(comp_data, columns=['Country', 'Air_Units', 'Navy_Units', 'Ground_Units'])
comp_df.to_csv('../data/force_composition.csv', index=False)

# --- 2. Army Size Map ---
map_df = comp_df[['Country', 'Ground_Units']].copy()
map_df.rename(columns={'Ground_Units': 'Army_Size'}, inplace=True)
map_df.to_csv('../data/army_size_map.csv', index=False)

# --- 3. Budget Allocation ---
budget_total = 800_000_000_000
labels = ['Air Force', 'Navy', 'Ground Forces', 'Cyber Command', 'Space Force']
allocations = np.random.dirichlet(np.ones(len(labels))) * budget_total
budget_df = pd.DataFrame({
    'Force_Type': labels,
    'Budget_USD_Billions': np.round(allocations / 1e9, 2)
})
budget_df.to_csv('../data/budget_allocation.csv', index=False)

# --- 4. Sunburst Hierarchy ---
sunburst = []
for country in countries:
    for force in force_types:
        units = {
            'Air': ['Fighter Jets', 'Bombers', 'Transport Aircraft'],
            'Navy': ['Destroyers', 'Submarines', 'Aircraft Carriers'],
            'Ground': ['Infantry', 'Tanks', 'Artillery']
        }[force]
        for unit in units:
            count = np.random.randint(50, 1200)
            sunburst.append([force, unit, country, count])
sunburst_df = pd.DataFrame(sunburst, columns=['Force_Type', 'Unit_Type', 'Country', 'Count'])
sunburst_df.to_csv('../data/sunburst_force_hierarchy.csv', index=False)

print("✅ All synthetic data saved to /data/")