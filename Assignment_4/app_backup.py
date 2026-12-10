import streamlit as st
import pandas as pd
import plotly.express as px

# Track the currently selected study location
if "selected_location" not in st.session_state:
    st.session_state.selected_location = None


# Update selection when a chart point is clicked
def select_location(chart_key):
    points = st.session_state[chart_key].selection.points

    if points:
        clicked_location = points[0]["customdata"][0]

        # Toggle off if the selected location is clicked again
        if st.session_state.selected_location == clicked_location:
            st.session_state.selected_location = None
        else:
            st.session_state.selected_location = clicked_location

# Configure the application
st.set_page_config(
    page_title="CDRLC Study Space Analysis",
    layout="wide"
)

# Application title
st.title("CDRLC Study Space Analysis")

st.write(
    """
    This interactive dashboard explores seat availability and
    consistency across six study locations in UIC's CDRLC building.
    Use the visualizations to compare overall reliability, examine
    availability patterns throughout the day, and investigate
    differences across weekdays.
    """
)

with st.expander("How to use this dashboard"):
    st.markdown(
        """
        - **Reliability scatterplot:** Compare average seat availability
          and variability across study locations.
        - **Temporal line chart:** Examine how availability changes
          throughout the day.
        - **Weekday filter:** Update both visualizations to examine
          a specific weekday or all weekdays.
        - **Linked selection:** Click a data point (marker) in either
          chart to highlight that location in both visualizations.
          In the temporal chart, click one of the five markers rather
          than the connecting line.
        - **Clear selection:** Restore all locations to full visibility.
        - **Hover:** View additional details and observation counts.
        """
    )

# Load the dataset
df = pd.read_csv("../Data/transformed_study_data.csv")


# Weekday filter
st.sidebar.header("Filters")

day_options = ["All Weekdays", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

selected_day = st.sidebar.selectbox(
    "Select a weekday:",
    day_options
)

# Filter the dataset
if selected_day == "All Weekdays":
    filtered_df = df.copy()
else:
    filtered_df = df[df["day_of_week"] == selected_day]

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

# Display the amount of data included after filtering
st.sidebar.caption(
    f"Showing {len(filtered_df)} observations "
    f"across {filtered_df['date'].nunique()} dates."
)

# Clear selected location
if st.sidebar.button("Clear Location Selection"):
    st.session_state.selected_location = None


# Calculate reliability statistics for each location
reliability = (
    filtered_df.groupby("location")["availability_rate"]
    .agg(["mean", "std", "count"])
    .reset_index()
)

# Convert availability measures to percentages
reliability["mean"] *= 100
reliability["std"] *= 100

# Calculate overall reference values
mean_reference = reliability["mean"].mean()
std_reference = reliability["std"].mean()

# Display the reliability scatterplot
st.subheader("Study Space Reliability")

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

# Add quadrant explanations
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

st.plotly_chart(
    fig,
    use_container_width=True,
    key="reliability_chart",
    on_select=lambda: select_location("reliability_chart"),
    selection_mode="points"
)

# Calculate average availability by location and time
temporal = (
    filtered_df.groupby(["location", "time"])["availability_rate"]
    .agg(["mean", "count"])
    .reset_index()
)

# Convert availability to percentages
temporal["mean"] *= 100

# Ensure times appear in chronological order
time_order = ["9 AM", "11 AM", "1 PM", "3 PM", "5 PM"]

temporal["time"] = temporal["time"].replace({
    "9:00": "9 AM",
    "11:00": "11 AM",
    "13:00": "1 PM",
    "15:00": "3 PM",
    "17:00": "5 PM"
})

temporal["time"] = pd.Categorical(
    temporal["time"],
    categories=time_order,
    ordered=True
)

temporal = temporal.sort_values("time")

# Display the temporal line chart
st.subheader("Availability Throughout the Day")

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

st.plotly_chart(
    fig2,
    use_container_width=True,
    key="temporal_chart",
    on_select=lambda: select_location("temporal_chart"),
    selection_mode="points",
    config={"clickDistance": 10}
)