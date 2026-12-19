import pandas as pd

# import numpy as np

# 1. Rebuild PJM dataset
years = [2025]
halves = ["Jan_Jun", "Jul_Dec"]

dfs = []
for y in years:
    for h in halves:
        url = f"https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_{y}_{h}.csv"
        df = pd.read_csv(url)
        dfs.append(df)

full = pd.concat(dfs, ignore_index=True)

# import pandas as pd

# Ensure datetime
full["Local Time at End of Hour"] = pd.to_datetime(full["Local Time at End of Hour"])

# Find index of max generation per BA
idx = full.groupby("Balancing Authority")["Net Generation (MW)"].idxmax()

# Extract those rows
ba_max = full.loc[idx]

# Sort by maximum generation
ba_max_sorted = ba_max.sort_values("Net Generation (MW)", ascending=False)

print(
    ba_max_sorted.head(3)[
        ["Balancing Authority", "Local Time at End of Hour", "Net Generation (MW)"]
    ]
)

# Remove AVA (outlier)
ba_top20 = ba_max_sorted[
    (ba_max_sorted["Balancing Authority"] != "AVA")
    & (ba_max_sorted["Balancing Authority"] != "WACM")
    & (ba_max_sorted["Balancing Authority"] != "NWMT")
].head(20)


import plotly.express as px

fig = px.bar(
    ba_top20,
    x="Balancing Authority",
    y="Net Generation (MW)",
    color="Net Generation (MW)",
    color_continuous_scale="Viridis",
    title="Top 20 Balancing Authorities by Maximum Net Generation (Excluding AVA)",
    hover_data=["Local Time at End of Hour"],
)

fig.update_layout(
    xaxis_title="Balancing Authority",
    yaxis_title="Maximum Net Generation (MW)",
    template="plotly_white",
    height=600,
)

fig.show()
