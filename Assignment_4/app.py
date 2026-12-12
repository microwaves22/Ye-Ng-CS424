import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


# Application state
if "selected_location" not in st.session_state:
    st.session_state.selected_location = None


# Update the selected location when a chart point is clicked
def select_location(chart_key):
    points = st.session_state[chart_key].selection.points

    if points:
        clicked_location = points[0]["customdata"][0]

        # Deselect the location if it is clicked again
        if st.session_state.selected_location == clicked_location:
            st.session_state.selected_location = None
        else:
            st.session_state.selected_location = clicked_location


# Dashboard setup
st.set_page_config(
    page_title="CDRLC Study Space Analysis",
    layout="wide"
)

st.title("CDRLC Study Space Analysis")

st.write(
    """
    This interactive dashboard explores seat availability and
    consistency across six study locations in UIC's CDRLC building.
    Use the visualizations to compare overall reliability, examine
    availability patterns throughout the day, and investigate
    differences across weekdays.

    Select a location in either visualization to highlight it in both
    charts. Scroll between the visualizations to compare its results.
    """
)

# Explain dashboard features and interactions
with st.expander("How to use this dashboard"):
    st.markdown(
        """
        - **Reliability scatterplot:** Compare average seat availability
          and variability across study locations.
        - **Temporal line chart:** Examine how availability changes
          throughout the day.
        - **Weekday filter:** Update the visualizations, including the
          clustering section, to examine a specific weekday or all weekdays.
        - **Linked selection:** Click a data point (marker) in either
          chart to highlight that location in both visualizations.
          In the temporal chart, click one of the five markers
          rather than the connecting line.
        - **Clear selection:** Restore all locations to full visibility.
        - **Reliability clustering (extra credit):** Scroll to the bottom
          to see K-Means groups of the six locations. Use the sidebar to
          change the number of clusters (k), choose whether to cluster on
          variability or midday drop, and turn feature standardization
          on or off.
        - **Silhouette score:** Higher values mean locations sit closer
          to their own cluster than to others. With only six locations,
          treat clusters as exploratory.
        - **Hover:** View additional details and observation counts.
        """
    )


# Load and filter data
df = pd.read_csv("../Data/transformed_study_data.csv")

st.sidebar.header("Filters")

day_options = [
    "All Weekdays",
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday"
]

selected_day = st.sidebar.selectbox(
    "Select a weekday:",
    day_options
)

# Filter observations by weekday
if selected_day == "All Weekdays":
    filtered_df = df.copy()
else:
    filtered_df = df[df["day_of_week"] == selected_day]

# Define consistent location colors and ordering
location_order = [
    "1st Floor Sandella Cafe",
    "1st Floor Lobby Area",
    "1st Floor CS Study Lounge",
    "2nd Floor CS Study Lounge Collaborative",
    "2nd Floor CS Study Lounge Quiet",
    "4th Floor Study lounge"
]

location_colors = {
    "1st Floor Sandella Cafe": "#4EA8DE",
    "1st Floor Lobby Area": "#FFBE0B",
    "1st Floor CS Study Lounge": "#52B788",
    "2nd Floor CS Study Lounge Collaborative": "#FF6B6B",
    "2nd Floor CS Study Lounge Quiet": "#F15BB5",
    "4th Floor Study lounge": "#2EC4B6"
}

# Display the number of observations and dates
st.sidebar.caption(
    f"Showing {len(filtered_df)} observations "
    f"across {filtered_df['date'].nunique()} dates."
)

# Clear the current location selection
if st.sidebar.button("Clear Location Selection"):
    st.session_state.selected_location = None

# Clustering controls (extra credit portion)
FEATURES_STD = "Mean availability + Std dev"
FEATURES_DROP = "Mean availability + Midday drop (9 AM minus 1 PM)"


st.sidebar.header("Clustering (Extra Credit)")

k_clusters = st.sidebar.slider(
    "Number of clusters (k)",
    min_value=2,
    max_value=4,
    value=3
)

feature_choice = st.sidebar.radio(
    "Cluster locations on:",
    [FEATURES_STD, FEATURES_DROP]
)

standardize = st.sidebar.checkbox(
    "Standardize features",
    value=True,
    help="Rescales each feature to mean 0 and standard deviation 1 so "
         "neither feature dominates the distance calculation."
)

# Reliability scatterplot

# Calculate mean availability, standard deviation, and observation count
reliability = (
    filtered_df.groupby("location")["availability_rate"]
    .agg(["mean", "std", "count"])
    .reset_index()
)

# Convert availability measures to percentages
reliability["mean"] *= 100
reliability["std"] *= 100

# Calculate reference values for the quadrant divisions
mean_reference = reliability["mean"].mean()
std_reference = reliability["std"].mean()

st.subheader("Study Space Reliability")

# Compare average availability and variability across locations
fig = px.scatter(
    reliability,
    x="mean",
    y="std",
    custom_data=["location", "count"],
    color="location",
    category_orders={"location": location_order},
    color_discrete_map=location_colors,
    hover_name="location",
    hover_data={
        "mean": ":.2f",
        "std": ":.2f",
        "count": True
    },
    labels={
        "mean": "Mean Availability (%)",
        "std": "Availability Standard Deviation (percentage points)",
        "location": "Study Location",
        "count": "Observations"
    },
    title="Average Availability vs. Variability",
)

# Format markers and hover details
fig.update_traces(
    marker=dict(size=8),
    hovertemplate=(
        "<b>%{hovertext}</b><br><br>"
        "Mean Availability = %{x:.2f}%<br>"
        "Availability Standard Deviation = %{y:.2f} percentage points<br>"
        "Observations = %{customdata[1]}"
        "<extra></extra>"
    )
)

# Add reference lines
fig.add_hline(
    y=std_reference,
    line_dash="dash",
    line_color="gray"
)

fig.add_vline(
    x=mean_reference,
    line_dash="dash",
    line_color="gray"
)

# Label the four quadrants
fig.add_annotation(
    x=mean_reference + (reliability["mean"].max() - mean_reference) / 2,
    y=std_reference * 0.82,
    text="High Availability<br>Low Variability",
    showarrow=False,
    font=dict(size=12, color="green")
)

fig.add_annotation(
    x=(reliability["mean"].min() + mean_reference) / 2,
    y=std_reference * 0.82,
    text="Low Availability<br>Low Variability",
    showarrow=False,
    font=dict(size=12, color="gray")
)

fig.add_annotation(
    x=mean_reference + (reliability["mean"].max() - mean_reference) / 2,
    y=std_reference + (reliability["std"].max() - std_reference) / 2,
    text="High Availability<br>High Variability",
    showarrow=False,
    font=dict(size=12, color="gray")
)

fig.add_annotation(
    x=(reliability["mean"].min() + mean_reference) / 2,
    y=std_reference + (reliability["std"].max() - std_reference) / 2,
    text="Low Availability<br>High Variability",
    showarrow=False,
    font=dict(size=12, color="gray")
)

# Configure scatterplot layout and legend
fig.update_layout(
    legend_title_text="Study Location",
    height=600,
    legend_itemclick=False,
    legend_itemdoubleclick=False
)

# Highlight the selected location
for trace in fig.data:
    trace.opacity = (
        1.0
        if st.session_state.selected_location is None
        or trace.name == st.session_state.selected_location
        else 0.15
    )

# Display scatterplot and enable location selection
st.plotly_chart(
    fig,
    use_container_width=True,
    key="reliability_chart",
    on_select=lambda: select_location("reliability_chart"),
    selection_mode="points"
)


# Temporal line chart

# Calculate mean availability and observation count by location and time
temporal = (
    filtered_df.groupby(["location", "time"])["availability_rate"]
    .agg(["mean", "count"])
    .reset_index()
)

# Convert availability to percentages
temporal["mean"] *= 100

# Define the chronological order of time periods
time_order = ["9 AM", "11 AM", "1 PM", "3 PM", "5 PM"]

temporal["time"] = temporal["time"].replace({
    "9:00": "9 AM",
    "11:00": "11 AM",
    "13:00": "1 PM",
    "15:00": "3 PM",
    "17:00": "5 PM"
})

# Set time periods in chronological order
temporal["time"] = pd.Categorical(
    temporal["time"],
    categories=time_order,
    ordered=True
)

temporal = temporal.sort_values("time")

st.subheader("Availability Throughout the Day")

# Show average availability across time periods
fig2 = px.line(
    temporal,
    x="time",
    y="mean",
    custom_data=["location", "count"],
    color="location",
    category_orders={
        "location": location_order,
        "time": time_order
    },
    color_discrete_map=location_colors,
    markers=True,
    hover_name="location",
    hover_data={
        "mean": ":.2f",
        "count": True
    },
    labels={
        "time": "Time of Day",
        "mean": "Mean Availability (%)",
        "location": "Study Location",
        "count": "Observations"
    },
    title="Average Seat Availability by Time of Day"
)

# Format markers and hover details
fig2.update_traces(
    marker=dict(size=8),
    hovertemplate=(
        "<b>%{hovertext}</b><br><br>"
        "Time of Day = %{x}<br>"
        "Mean Availability = %{y:.2f}%<br>"
        "Observations = %{customdata[1]}"
        "<extra></extra>"
    )
)

# Configure line chart layout and hover behavior
fig2.update_layout(
    legend_title_text="Study Location",
    height=600,
    hovermode="closest",
    hoverdistance=30
)

# Highlight the selected location
for trace in fig2.data:
    trace.opacity = (
        1.0
        if st.session_state.selected_location is None
        or trace.name == st.session_state.selected_location
        else 0.15
    )

# Display line chart and enable linked location selection
st.plotly_chart(
    fig2,
    use_container_width=True,
    key="temporal_chart",
    on_select=lambda: select_location("temporal_chart"),
    selection_mode="points",
    config={"clickDistance": 10}
)

# Automated reliability clustering (extra credit)
st.header("Automated Reliability Clustering")
st.write(
    "K-means groups of the six locations. Use the sidebar to change "
    "k, the features, and standardization. Respects the weekday filter."
)

short_names = {
    "1st Floor Sandella Cafe": "Sandella Cafe",
    "1st Floor Lobby Area": "Lobby Area",
    "1st Floor CS Study Lounge": "1F CS Lounge",
    "2nd Floor CS Study Lounge Collaborative": "2F Collaborative",
    "2nd Floor CS Study Lounge Quiet": "2F Quiet",
    "4th Floor Study lounge": "4F Lounge",
}

# Midday drop: mean availability at 9 AM minus mean availability at 1 PM
by_time = temporal.pivot_table(
    index="location", columns="time", values="mean", observed=True
)
midday_drop = (by_time["9 AM"] - by_time["1 PM"]).rename("drop").reset_index()

cluster_df = reliability.merge(midday_drop, on="location")
cluster_df["short"] = cluster_df["location"].map(short_names)

if len(cluster_df) <= k_clusters:
    st.warning("Not enough locations in the current filter to form this many clusters.")
    st.stop()

y_col = "std" if feature_choice == FEATURES_STD else "drop"
y_label = (
    "Availability Std Dev (pp)"
    if feature_choice == FEATURES_STD
    else "Midday Drop, 9 AM - 1 PM (pp)"
)
features = ["mean", y_col]

X = cluster_df[features].to_numpy()
X_scaled = StandardScaler().fit_transform(X) if standardize else X

# Cluster for every k so the silhouette scores can be compared
labels_by_k = {}
silhouette_by_k = {}
for k in range(2, min(4, len(cluster_df) - 1) + 1):
    labels = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(X_scaled)
    labels_by_k[k] = labels
    silhouette_by_k[k] = silhouette_score(X_scaled, labels)

# Order clusters from highest to lowest mean availability
cluster_df["_raw"] = labels_by_k[k_clusters]
order_map = {
    raw: f"Cluster {i + 1}"
    for i, raw in enumerate(
        cluster_df.groupby("_raw")["mean"].mean().sort_values(ascending=False).index
    )
}
cluster_df["cluster"] = cluster_df["_raw"].map(order_map)
cluster_names = [f"Cluster {i + 1}" for i in range(k_clusters)]

# Manual quadrant from the reliability scatterplot reference lines
availability = cluster_df["mean"].ge(mean_reference).map({True: "High", False: "Low"})
variability = cluster_df["std"].ge(std_reference).map({True: "High", False: "Low"})
cluster_df["quadrant"] = availability + " Availability, " + variability + " Variability"

st.metric("Silhouette Score", f"{silhouette_by_k[k_clusters]:.2f}")
st.caption(
    "Silhouette by k: "
    + ", ".join(f"k={k}: {s:.2f}" for k, s in silhouette_by_k.items())
)

fig3 = px.scatter(
    cluster_df,
    x="mean",
    y=y_col,
    color="cluster",
    text="short",
    custom_data=["location"],
    category_orders={"cluster": cluster_names},
    color_discrete_sequence=["#1D3557", "#E76F51", "#8D99AE", "#9B5DE5"],
    labels={"mean": "Mean Availability (%)", y_col: y_label, "cluster": "Cluster"},
    title=f"K-Means Clusters (k = {k_clusters})",
)
fig3.update_traces(
    marker=dict(size=13),
    textposition="top center",
    hovertemplate="<b>%{customdata[0]}</b><br>Mean: %{x:.2f}%<br>" + y_label + ": %{y:.2f}<extra></extra>",
)

centroids = cluster_df.groupby("cluster", observed=True)[features].mean().reset_index()
fig3.add_scatter(
    x=centroids["mean"],
    y=centroids[y_col],
    mode="markers",
    marker=dict(symbol="x", size=14, color="black", line=dict(width=2)),
    name="Centroids",
    hovertemplate="<b>%{fullData.name}</b><br>Mean: %{x:.2f}%<br>" + y_label + ": %{y:.2f}<extra></extra>",
)

# Ring the location selected in the other charts
selected_row = cluster_df[cluster_df["location"] == st.session_state.selected_location]
if not selected_row.empty:
    fig3.add_scatter(
        x=selected_row["mean"],
        y=selected_row[y_col],
        mode="markers",
        marker=dict(symbol="circle-open", size=26, color="black", line=dict(width=2)),
        name="Selected location",
        hoverinfo="skip",
    )

fig3.update_layout(height=550)
st.plotly_chart(fig3, use_container_width=True, key="cluster_chart")

# Cluster summary
summary = (
    cluster_df.groupby("cluster")
    .agg(
        Locations=("short", ", ".join),
        Count=("short", "size"),
        Mean=("mean", "mean"),
        Std=("std", "mean"),
        Drop=("drop", "mean"),
    )
    .reset_index()
    .rename(columns={
        "cluster": "Cluster",
        "Mean": "Avg. Mean (%)",
        "Std": "Avg. Std Dev (pp)",
        "Drop": "Avg. 9 AM - 1 PM Drop (pp)",
    })
)
st.subheader("Cluster Summary")
st.dataframe(summary.round(2), hide_index=True, use_container_width=True)

# Membership with manual quadrant
membership = (
    cluster_df.sort_values(["cluster", "mean"], ascending=[True, False])
    [["short", "cluster", "quadrant", "mean", "std", "drop"]]
    .rename(columns={
        "short": "Location",
        "cluster": "Cluster",
        "quadrant": "Manual Quadrant",
        "mean": "Mean (%)",
        "std": "Std Dev (pp)",
        "drop": "9 AM - 1 PM Drop (pp)",
    })
)
st.subheader("Cluster Membership vs. Manual Quadrants")
st.dataframe(membership.round(2), hide_index=True, use_container_width=True)