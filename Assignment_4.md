# Task 1: Visual Analytics Interface



## DELETE THIS LATER: The plan for splitting the work
* Task 1 - Elizabeth
* Task 2 - Elizabeth & Michelle
* Task 3 - Elizabeth & Michelle
* Task 4 - Elizabeth & Michelle
* Extra Credit - Michelle



## Setup & Running Instructions

* **Prerequisites:** Python 3 and pip.
* **Data:** The dashboard uses `Data/transformed_study_data.csv`, located in the repository's `Data` folder.
* **Application:** The Streamlit dashboard is implemented in `Assignment_4/app.py`.
* **Installation & Execution:** Refer to [`Assignment_4/README.md`](Assignment_4/README.md) for detailed instructions on setting up the environment, installing dependencies, and running the dashboard locally.

## 1. Build Your Final Visual Analytics Interface

### Multiple Visualizations

The final dashboard includes two complementary visualizations:

- **Study Space Reliability Scatterplot:** Compares the mean seat availability and variability in seat availability across the six study locations. This helps identify which locations have consistently high or low seat availability and which experience greater fluctuations.

- **Temporal Availability Line Chart:** Displays mean seat availability across five time periods (9 AM, 11 AM, 1 PM, 3 PM, and 5 PM). This helps users examine temporal patterns, identify changes in availability throughout the day, and compare these patterns across locations.

Together, these visualizations provide two perspectives on study-space availability: overall reliability across locations and temporal changes throughout the day.

![Reliability Scatterplot](Visualizations_4/reliability_scatterplot_4.png)
**Figure 1.** Study Space Reliability Scatterplot comparing mean seat availability and variability across the six study locations.

![Temporal Availability Line Chart](Visualizations_4/temporal_line_chart_4.png)
**Figure 2.** Temporal Availability Line Chart showing mean seat availability across five time periods for the six study locations.

### Coordinated Interaction

The dashboard implements linked selection between the two visualizations. When a user clicks a location in either chart, that location remains highlighted in both visualizations, while the other locations become less visible. Clicking the selected location again or using the "Clear Location Selection" button restores all locations to full visibility.

This allows users to follow the same study location across both visualizations and compare its overall reliability with its temporal availability patterns.

![Coordinated Scatterplot](Visualizations_4/coordinated_scatterplot_4.png)
**Figure 3.** Coordinated location selection highlighting the same study location across both visualizations.

![Coordinated Line Chart](Visualizations_4/coordinated_line_chart_4.png)
**Figure 4.** Coordinated location selection highlighting the same study location across both visualizations.

### Meaningful Interactions

The dashboard provides additional interactions to support data exploration:

- **Weekday Filter:** Allows users to select a specific weekday or view all weekdays. Both visualizations update based on the selected filter, allowing users to compare availability patterns across different days.
- **Hover Details:** Displays additional information when users hover over data points, including mean availability, variability, time of day, and observation counts.
- **Clear Location Selection:** Allows users to restore all locations to full visibility after selecting a location.

![Weekly Filter on Scatterplot](Visualizations_4/friday_scatterplot_4.png)
**Figure 5.** Weekday filter on Friday applied to the Study Space Reliability Scatterplot.

![Weekly Filter on Line Chart](Visualizations_4/friday_line_chart_4.png)
**Figure 6.** Weekday filter on Friday applied to the Temporal Availability Line Chart.

### New Functionality Beyond Assignment 3

Assignment 4 builds on the visualizations developed in previous assignments by integrating them into a single interactive Streamlit dashboard focused on study-space availability and reliability. While the earlier assignments focused on developing and evaluating individual visualizations, the final dashboard combines these views into a more comprehensive tool for exploring seat availability across study locations and throughout the day.

The dashboard also introduces new functionality, including coordinated location selection, a clear selection button, and a weekday filter. Coordinated selection allows users to highlight the same location in both visualizations, while the clear button restores all locations to full visibility. Unlike Assignment 3, which displayed averages across all weekdays, the new filter allows users to examine availability patterns for individual weekdays. Together, these additions provide a more flexible and connected way to compare study-space reliability and availability across locations, times, and weekdays.

### Assignment 3 Evaluation-Driven Refinements

The Assignment 3 evaluation revealed opportunities to improve how users interpret and compare information in the visualizations. Participants achieved higher overall accuracy with the static visualization (70.8%) than with the interactive visualization (50.0%). Looking specifically at the task of identifying quantitative differences, participants achieved 83.3% accuracy with the static visualization and 41.7% with the interactive visualization. These results suggested that navigating between views and interpreting the interactive visualizations may have made comparisons more difficult. In response, Assignment 4 brings the visualizations together in one dashboard, displays all five time periods simultaneously in the temporal line chart, and adds quadrant labels to provide clearer context for interpreting the reliability scatterplot. These changes are intended to make comparisons across locations and time periods more direct and easier to understand.

The evaluation also showed that participants took longer to complete tasks with the interactive visualization (159.1 seconds on average, compared to 112.3 seconds for the static visualization) and reported slightly lower confidence (5.9 compared to 6.5). This highlighted an opportunity to make exploration more straightforward and reduce the effort required to compare information across views. Assignment 4 addresses this through linked location selection, allowing users to follow the same study location across both visualizations without having to independently identify it in each chart. This creates a more connected exploration experience and helps users relate overall study-space reliability to availability patterns throughout the day.

### Before
![Static Visualization From Assignment 3](Visualizations_4/static_3.png)
**Figure 7.** Assignment 3 original static visualization with no coordination between views.

![Interactive Visualization From Assignment 3](Visualizations_4/interactive_3.png)
**Figure 8.** Assignment 3 original interactive visualization with no coordination between views.

### After
![Reliability Scatterplot](Visualizations_4/reliability_scatterplot_4.png)
**Figure 9.** Assignment 4 Study Space Reliability Scatterplot showing mean seat availability and variability across the six study locations and is coordinated with another plot.

![Temporal Availability Line Chart](Visualizations_4/temporal_line_chart_4.png)
**Figure 10.** Assignment 4 Temporal Availability Line Chart showing mean seat availability across five time periods and is coordinated with another plot.

## 2. Investigate Your Data and Report Findings

### Finding 1

### Finding 2

### Finding 3

### Unresolved Question

## 3. Document the Evolution of Your Project

## 4. Development Process and Individual Contributions

### Technical Challenges

### Team Contributions

## Extra Credit: Automated Reliability Clustering & Parameter Control
