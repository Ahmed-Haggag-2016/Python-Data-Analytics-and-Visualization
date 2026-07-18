# Python-Data-Visualization
A Python Rebo for Data Visualization
----
Objective
This is a Python Rebo focused on data visualization and storytelling: given a type of plot (dashboard, Sankey diagram, etc.), The task is to recreate a similar visual that tells the same story using a dummy dataset and Python scripts for data generation and visualization.


Labeling Steps
1. Find and Analyze the Dashboard/Graph
The data row begins with searching the web for a reference image of a business-related dashboard or graph that matches the chart description you are given. For example, you may search for something such as “dashboard for business software”.

When you find a reference image, you will need to obtain the direct URL to the image itself. You can do this by right-clicking on the image and selecting “Copy Image Address”.

Carefully inspect your reference image. Your objective is to creatively expand on this reference image, capturing the core features while developing datasets and visualizations that reflect real-world situations.

2. Generate Data To Tell the Business Story
Write a data creation script within the scripts folder (../scripts/data_gen.py) that:

Uses only pandas and numpy.
Generates at least two datasets (as DataFrames or Numpy arrays) into the data folder, such as (../data/sales_data.csv and ../data/local_sales_data.csv)
Tells a similar story based on your reference image, reflects real-world situations, and contains enough detail to fully recreate the image.


3. Recreate the Visualization
Write a visualization script within the scripts folder (../scripts/viz.py) that:

Uses only pandas, numpy, and plotly (library is known as dash)
You can use the pip install dash command to install Plotly Dash.
Reads the generated files from your data creation script.
Generates one HTML file of an interactive dashboard into the outputs folder (../outputs/golden_image.html) using Plotly's HTML export method.
Works and can be interacted with properly.
Contains visuals that adhere to the following style guidelines:
Typography: titles MUST be bold, and properly formatted legends and labels.
Layout: Well-organized legend placement, appropriate spacing.
Legends: If a legend is present, ensure it is clearly displayed and boxed, if appropriate.
Color Palette: Use a professional and aesthetically pleasing color scheme. The color palette should complement the data and enhance readability.
Overall Quality: The final result should be polished and suitable for a business presentation or publication.


Folder Structure Overview
<data_row_id>/
├── data/
│   ├── sample.npy
│   ├── dataframe2.csv
│   └── dataframe.csv          # Generated .csv and/or npy files
│
├── scripts/
│   ├── data_gen.py            # Data generation script
│   └── viz.py                 # Visualization script
│
├── outputs/
│   └── dashboard.html         # Interactive html generated using viz.py
├── upload.py 	             # Script to upload your work



