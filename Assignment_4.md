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

### Finding 1: Does Higher Seat Availability Correspond to More Consistent Availability Across Study Locations?

#### Analytical Question
Do study locations with higher average seat availability also provide more consistent availability, or do some locations experience substantial fluctuations despite having relatively high average availability?

#### Analytical Process
I used the Study Space Reliability Scatterplot with all weekdays selected to examine differences in seat availability and consistency across the six study locations. I hovered over each data point to collect its mean availability and standard deviation, then compared these measurements across locations. I also examined the locations' positions relative to the scatterplot's reference lines and quadrant labels to identify patterns between average availability and variability.

#### Finding
The results suggest that higher average seat availability does not necessarily correspond to greater variability, and that some locations offer a more dependable combination of availability and consistency than others.

The 1st Floor CS Study Lounge provides the clearest example. It had the highest mean availability (71.84%) and the lowest standard deviation (14.02 percentage points), indicating that its relatively high availability was also consistent across the observations.

However, the 1st Floor Sandella Cafe demonstrates that a moderate average availability does not necessarily mean availability is consistent. Although its mean availability was 56.16%, its standard deviation was 29.70 percentage points, indicating substantially greater fluctuations. Similarly, the 2nd Floor CS Study Lounge Quiet had both the lowest mean availability (40.41%) and highest standard deviation (31.73 percentage points).

These comparisons show that study locations differ not only in how many seats are available on average, but also in how predictable that availability is. In particular, the 1st Floor CS Study Lounge stands out as a location that combines high availability with relatively low variability.

#### Supporting Evidence
![Reliability Scatterplot](Visualizations_4/reliability_scatterplot_4.png)

| Study Location | Mean Availability (%) | Standard Deviation (percentage points) |
|:---|---:|---:|
| 1st Floor Sandella Cafe | 56.16 | 29.70 |
| 1st Floor Lobby Area | 43.01 | 15.18 |
| 1st Floor CS Study Lounge | **71.84** | **14.02** |
| 2nd Floor CS Study Lounge Collaborative | 52.91 | 16.33 |
| 2nd Floor CS Study Lounge Quiet | **40.41** | **31.73** |
| 4th Floor Study Lounge | 57.53 | 15.86 |

### **Key Comparisons**

- **Highest availability and reliability:** The 1st Floor CS Study Lounge had the highest mean availability (71.84%) and lowest standard deviation (14.02), suggesting that it provided the most reliable seat availability among the six locations.
- **Lowest availability and reliability:** The 2nd Floor CS Study Lounge Quiet had the lowest mean availability (40.41%) and highest standard deviation (31.73), indicating that it had both lower average availability and less reliable, more fluctuating seat availability.
- **Moderate availability with lower reliability:** Sandella Cafe had a mean availability of 56.16%, but its standard deviation was 29.70. Despite having higher average availability than the Lobby Area and both 2nd Floor study lounges, its seat availability was considerably less consistent.
- **Similar average availability but different reliability:** Sandella Cafe and the 4th Floor Study Lounge had relatively similar mean availability (56.16% and 57.53%, respectively), but their standard deviations differed substantially (29.70 and 15.86). This demonstrates that similar average availability does not necessarily translate to similar reliability.

#### Interpretation and Limitations
The results suggest that students may benefit from considering both average availability and consistency when choosing a study location. A location with relatively high average availability may still experience substantial fluctuations, making available seating less predictable.

However, the analysis is descriptive and does not establish why availability differs between locations. Additionally, the observations cover a limited number of days and time periods, so the results may not represent longer-term patterns.

### Finding 2: 



### Finding 3



### Questions the Data Could Not Resolve



## 3. Document the Evolution of Your Project

## 4. Development Process and Individual Contributions

### Technical Challenges

### Team Contributions

## Extra Credit: Automated Reliability Clustering & Parameter Control
