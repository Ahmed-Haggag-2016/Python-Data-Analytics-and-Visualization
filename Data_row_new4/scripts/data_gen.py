#!/usr/bin/env python3
"""
data_gen.py

Generates:
  - ../data/product_sales.csv     (Category → Subcategory → Product → Sales)
  - ../data/category_colors.csv   (Category → Color mapping)
"""

import numpy as np
import pandas as pd

def generate_product_sales(path="../data/product_sales.csv"):
    np.random.seed(1)
    data = []

    hierarchy = {
        "Electronics": {
            "Phones":      ["iPhone", "Galaxy S", "Pixel"],
            "Laptops":     ["MacBook", "XPS", "ThinkPad"]
        },
        "Home & Garden": {
            "Furniture":   ["Chair", "Table", "Sofa"],
            "Decor":       ["Vase", "Mirror", "Lamp"]
        },
        "Clothing": {
            "Men":         ["T-Shirt", "Jeans", "Jacket"],
            "Women":       ["Dress", "Skirt", "Blouse"]
        }
    }

    for cat, subs in hierarchy.items():
        for sub, products in subs.items():
            for prod in products:
                sales = np.random.randint(500, 5000)
                data.append((cat, sub, prod, sales))

    df = pd.DataFrame(data, columns=["Category", "Subcategory", "Product", "Sales"])
    df.to_csv(path, index=False)
    print(f"✅ Wrote sales data to {path}")

def generate_category_colors(path="../data/category_colors.csv"):
    color_map = {
        "Electronics": "#1f77b4",
        "Home & Garden": "#2ca02c",
        "Clothing": "#d62728"
    }
    df = pd.DataFrame(list(color_map.items()), columns=["Category", "Color"])
    df.to_csv(path, index=False)
    print(f"✅ Wrote color mapping to {path}")

if __name__ == "__main__":
    generate_product_sales()
    generate_category_colors()