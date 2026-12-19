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


# Sum of max generation for top 20 BAs
top20_sum = ba_top20["Net Generation (MW)"].sum()

# Sum of max generation for ALL BAs (excluding AVA & WACM & NWMT)
total_max_sum = ba_max_sorted[
    (ba_max_sorted["Balancing Authority"] != "AVA")
    & (ba_max_sorted["Balancing Authority"] != "WACM")
    & (ba_max_sorted["Balancing Authority"] != "NWMT")
]["Net Generation (MW)"].sum()

fraction = top20_sum / total_max_sum
# fraction

percentage = 100 * fraction
print("top 20 sum (MW):", top20_sum)
print("total_max_sum: ", total_max_sum)
print("percentage: ", percentage)


from scipy.stats import norm

# -----------------------------
# 1. Load and concatenate files
# -----------------------------
years = [2025]
halves = ["Jan_Jun", "Jul_Dec"]

dfs = []
for y in years:
    for h in halves:
        url = f"https://www.eia.gov/electricity/gridmonitor/sixMonthFiles/EIA930_BALANCE_{y}_{h}.csv"
        df = pd.read_csv(url)
        dfs.append(df)

full = pd.concat(dfs, ignore_index=True)

# Ensure datetime
full["Local Time at End of Hour"] = pd.to_datetime(full["Local Time at End of Hour"])

# Sort for rolling windows
full = full.sort_values(["Balancing Authority", "Local Time at End of Hour"])


def gaussian_outlier_cleaner(data, window=24, threshold=0.001):
    data = data.copy()

    # Prepare time index
    data["Local Time at End of Hour"] = pd.to_datetime(
        data["Local Time at End of Hour"]
    )

    data = data.drop_duplicates(subset=["Local Time at End of Hour"], keep="first")

    data = data.set_index("Local Time at End of Hour").sort_index()

    x = data["Net Generation (MW)"]

    # Rolling Gaussian model
    roll_mean = x.rolling(window).mean()
    roll_std = x.rolling(window).std()

    # Gaussian probability
    z = (x - roll_mean) / roll_std
    prob = 2 * (1 - norm.cdf(abs(z)))

    # Outlier mask
    outliers = prob < threshold

    # Replace outliers with rolling mean
    data.loc[outliers, "Net Generation (MW)"] = roll_mean[outliers]

    return data.reset_index()


# using drop down selectors to choose which BA to display in the interactive chart

# import pandas as pd
import plotly.graph_objects as go

# --------------------------------------------------
# 1. Identify available Balancing Authorities
# --------------------------------------------------

ba_list = sorted(full["Balancing Authority"].dropna().unique())

print(f"Number of Balancing Authorities: {len(ba_list)}")

# --------------------------------------------------
# 2. Apply Gaussian cleaning to all BAs
# --------------------------------------------------

full_clean = full.groupby("Balancing Authority", group_keys=False).apply(
    gaussian_outlier_cleaner, include_groups=False
)

# Restore Balancing Authority column if necessary
# by using the original grouping information.
# Instead, the cleaner can be applied per BA explicitly.

cleaned_dfs = []

for ba in ba_list:

    df_ba = full[full["Balancing Authority"] == ba].copy()

    df_clean = gaussian_outlier_cleaner(df_ba)

    df_clean["Balancing Authority"] = ba

    cleaned_dfs.append(df_clean)

full_clean = pd.concat(cleaned_dfs, ignore_index=True)

# --------------------------------------------------
# 3. Prepare Plotly figure
# --------------------------------------------------

fig = go.Figure()

default_ba = "PJM" if "PJM" in ba_list else ba_list[0]

for ba in ba_list:

    df_ba = full_clean[full_clean["Balancing Authority"] == ba].sort_values(
        "Local Time at End of Hour"
    )

    fig.add_trace(
        go.Scatter(
            x=df_ba["Local Time at End of Hour"],
            y=df_ba["Net Generation (MW)"] / 1000,
            mode="lines",
            name=ba,
            visible=(ba == default_ba),
            line=dict(width=1.5),
        )
    )

# --------------------------------------------------
# 4. Create dropdown menu
# --------------------------------------------------

buttons = []

for i, ba in enumerate(ba_list):

    visible = [False] * len(ba_list)
    visible[i] = True

    buttons.append(
        dict(
            label=ba,
            method="update",
            args=[{"visible": visible}, {"title": f"{ba} Net Generation Time Series"}],
        )
    )

# --------------------------------------------------
# 5. Format figure
# --------------------------------------------------

fig.update_layout(
    title=f"{default_ba} Net Generation Time Series",
    xaxis_title="Time",
    yaxis_title="Net Generation (GW)",
    template="plotly_white",
    height=650,
    hovermode="x unified",
    updatemenus=[
        dict(
            buttons=buttons,
            direction="down",
            showactive=True,
            active=ba_list.index(default_ba),
            x=0.01,
            y=1.15,
            xanchor="left",
            yanchor="top",
        )
    ],
    margin=dict(t=120),
)

# --------------------------------------------------
# 6. Save and display
# --------------------------------------------------

fig.write_html("BA_Net_Generation_Interactive.html")

print("Interactive chart saved.")

fig.show()


# Old

full_PJM = full[full["Balancing Authority"] == "PJM"].copy()

full_PJM_clean = full_PJM.groupby("Balancing Authority", group_keys=False).apply(
    gaussian_outlier_cleaner, include_groups=False
)


import matplotlib.pyplot as plt

# --- 1. Filter to PJM balancing authority ---
p = full_PJM_clean.copy()

# Ensure timestamp column is datetime
p["Local Time at End of Hour"] = pd.to_datetime(p["Local Time at End of Hour"])

# --- 3. Plot ---
plt.figure(figsize=(14, 6))

plt.plot(
    p["Local Time at End of Hour"],
    p["Net Generation (MW)"] / 1000,
    label="Net Generation (GW) NWMT",
    linewidth=1.5,
)
# plt.ylim(0,2000)
plt.title("PJM Net Generation Time Series")
plt.xlabel("Time")
plt.ylabel("GW")
plt.legend()
plt.grid(True)
# plt.tight_layout()
# plt.show()


plt.tight_layout()

# Save figure to file
plt.savefig("PJM_Net_Generation.png", dpi=150, bbox_inches="tight")

print("Figure saved as PJM_Net_Generation.png")

plt.show()


# import plotly.express as px

# Prepare data
p = full_PJM_clean.copy()

p["Local Time at End of Hour"] = pd.to_datetime(p["Local Time at End of Hour"])

# Convert MW to GW
p["Net Generation (GW)"] = p["Net Generation (MW)"] / 1000

# Create interactive time-series plot
fig = px.line(
    p,
    x="Local Time at End of Hour",
    y="Net Generation (GW)",
    title="PJM Net Generation Time Series",
    labels={
        "Local Time at End of Hour": "Time",
        "Net Generation (GW)": "Net Generation (GW)",
    },
)

fig.update_layout(template="plotly_white", height=600, hovermode="x unified")

# Save as interactive HTML
fig.write_html("PJM_Net_Generation.html")

print("Interactive figure saved as PJM_Net_Generation.html")

fig.show()
