# Task 1: Build Your Final Visual Analytics Interface

## Setup & Running Instructions

* **Prerequisites:** Python 3 and pip.
* **Data:** The dashboard uses `Data/transformed_study_data.csv`, located in the repository's `Data` folder.
* **Application:** The Streamlit dashboard is implemented in `Assignment_4/app.py`.
* **Installation & Execution:** Refer to [`Assignment_4/README.md`](Assignment_4/README.md) for detailed instructions on setting up the environment, installing dependencies, and running the dashboard locally.

## Multiple Visualizations

The final dashboard includes two complementary visualizations:

- **Study Space Reliability Scatterplot:** Compares the mean seat availability and variability in seat availability across the six study locations. This helps identify which locations have consistently high or low seat availability and which experience greater fluctuations.

- **Temporal Availability Line Chart:** Displays mean seat availability across five time periods (9 AM, 11 AM, 1 PM, 3 PM, and 5 PM). This helps users examine temporal patterns, identify changes in availability throughout the day, and compare these patterns across locations.

Together, these visualizations provide two perspectives on study-space availability: overall reliability across locations and temporal changes throughout the day.

![Reliability Scatterplot](Visualizations_4/reliability_scatterplot_4.png)
**Figure 1.** Study Space Reliability Scatterplot comparing mean seat availability and variability across the six study locations.

![Temporal Availability Line Chart](Visualizations_4/temporal_line_chart_4.png)
**Figure 2.** Temporal Availability Line Chart showing mean seat availability across five time periods for the six study locations.

## Coordinated Interaction

The dashboard implements linked selection between the two visualizations. When a user clicks a location in either chart, that location remains highlighted in both visualizations, while the other locations become less visible. Clicking the selected location again or using the "Clear Location Selection" button restores all locations to full visibility.

This allows users to follow the same study location across both visualizations and compare its overall reliability with its temporal availability patterns.

![Coordinated Scatterplot](Visualizations_4/coordinated_scatterplot_4.png)
**Figure 3.** Coordinated location selection highlighting the same study location across both visualizations.

![Coordinated Line Chart](Visualizations_4/coordinated_line_chart_4.png)
**Figure 4.** Coordinated location selection highlighting the same study location across both visualizations.

## Meaningful Interactions

The dashboard provides additional interactions to support data exploration:

- **Weekday Filter:** Allows users to select a specific weekday or view all weekdays. Both visualizations update based on the selected filter, allowing users to compare availability patterns across different days.
- **Hover Details:** Displays additional information when users hover over data points, including mean availability, variability, time of day, and observation counts.
- **Clear Location Selection:** Allows users to restore all locations to full visibility after selecting a location.

![Weekly Filter on Scatterplot](Visualizations_4/friday_scatterplot_4.png)
**Figure 5.** Weekday filter on Friday applied to the Study Space Reliability Scatterplot.

![Weekly Filter on Line Chart](Visualizations_4/friday_line_chart_4.png)
**Figure 6.** Weekday filter on Friday applied to the Temporal Availability Line Chart.

## New Functionality Beyond Assignment 3

Assignment 4 builds on the visualizations developed in previous assignments by integrating them into a single interactive Streamlit dashboard focused on study-space availability and reliability. While the earlier assignments focused on developing and evaluating individual visualizations, the final dashboard combines these views into a more comprehensive tool for exploring seat availability across study locations and throughout the day.

The dashboard also introduces new functionality, including coordinated location selection, a clear selection button, and a weekday filter. Coordinated selection allows users to highlight the same location in both visualizations, while the clear button restores all locations to full visibility. Unlike Assignment 3, which displayed averages across all weekdays, the new filter allows users to examine availability patterns for individual weekdays. Together, these additions provide a more flexible and connected way to compare study-space reliability and availability across locations, times, and weekdays.

## Assignment 3 Evaluation-Driven Refinements

The Assignment 3 evaluation revealed opportunities to improve how users interpret and compare information in the visualizations. Participants achieved higher overall accuracy with the static visualization (70.8%) than with the interactive visualization (50.0%). Looking specifically at the task of identifying quantitative differences, participants achieved 83.3% accuracy with the static visualization and 41.7% with the interactive visualization. These results suggested that navigating between views and interpreting the interactive visualizations may have made comparisons more difficult. In response, Assignment 4 brings the visualizations together in one dashboard, displays all five time periods simultaneously in the temporal line chart, and adds quadrant labels to provide clearer context for interpreting the reliability scatterplot. These changes are intended to make comparisons across locations and time periods more direct and easier to understand.

The evaluation also showed that participants took longer to complete tasks with the interactive visualization (159.1 seconds on average, compared to 112.3 seconds for the static visualization) and reported slightly lower confidence (5.9 compared to 6.5). This highlighted an opportunity to make exploration more straightforward and reduce the effort required to compare information across views. Assignment 4 addresses this through linked location selection, allowing users to follow the same study location across both visualizations without having to independently identify it in each chart. This creates a more connected exploration experience and helps users relate overall study-space reliability to availability patterns throughout the day.

## Before
![Static Visualization From Assignment 3](Visualizations_4/static_3.png)
**Figure 7.** Assignment 3 original static visualization with no coordination between views.

![Interactive Visualization From Assignment 3](Visualizations_4/interactive_3.png)
**Figure 8.** Assignment 3 original interactive visualization with no coordination between views.

## After
![Reliability Scatterplot](Visualizations_4/reliability_scatterplot_4.png)
**Figure 9.** Assignment 4 Study Space Reliability Scatterplot showing mean seat availability and variability across the six study locations and is coordinated with another plot.

![Temporal Availability Line Chart](Visualizations_4/temporal_line_chart_4.png)
**Figure 10.** Assignment 4 Temporal Availability Line Chart showing mean seat availability across five time periods and is coordinated with another plot.

# Task 2: Investigate Your Data and Report Findings

## Finding 1: Does Higher Seat Availability Correspond to More Consistent Availability Across Study Locations?

### **Analytical Question**
Do study locations with higher average seat availability also provide more consistent availability, or do some locations experience substantial fluctuations despite having relatively high average availability?

### **Analytical Process**
I used the Study Space Reliability Scatterplot with all weekdays selected to examine differences in seat availability and consistency across the six study locations. I hovered over each data point to collect its mean availability and standard deviation, then compared these measurements across locations. I also examined the locations' positions relative to the scatterplot's reference lines and quadrant labels to identify patterns between average availability and variability.

### **Finding**
The results suggest that higher average seat availability does not necessarily correspond to greater variability, and that some locations offer a more dependable combination of availability and consistency than others.

The 1st Floor CS Study Lounge provides the clearest example. It had the highest mean availability (71.84%) and the lowest standard deviation (14.02 percentage points), indicating that its relatively high availability was also consistent across the observations.

However, the 1st Floor Sandella Cafe demonstrates that a moderate average availability does not necessarily mean availability is consistent. Although its mean availability was 56.16%, its standard deviation was 29.70 percentage points, indicating substantially greater fluctuations. Similarly, the 2nd Floor CS Study Lounge Quiet had both the lowest mean availability (40.41%) and highest standard deviation (31.73 percentage points).

These comparisons show that study locations differ not only in how many seats are available on average, but also in how predictable that availability is. In particular, the 1st Floor CS Study Lounge stands out as a location that combines high availability with relatively low variability.

### **Supporting Evidence**
![Reliability Scatterplot](Visualizations_4/reliability_scatterplot_4.png)
**Figure 11.** Study Space Reliability Scatterplot showing mean seat availability and variability across the six study locations.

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

### **Interpretation and Limitations**
The results suggest that students may benefit from considering both average availability and consistency when choosing a study location. A location with relatively high average availability may still experience substantial fluctuations, making available seating less predictable.

However, the analysis is descriptive and does not establish why availability differs between locations. Additionally, the observations cover a limited number of days and time periods, so the results may not represent longer-term patterns.

## Finding 2: How Does Seat Availability Change Throughout the Day Across Study Locations?

### **Analytical Question**
How does seat availability change throughout the day at each study location, and which locations experience the greatest changes?

### **Analytical Process**
I used the Temporal Availability Line Chart with all weekdays selected to examine how mean seat availability changes throughout the day across the six study locations. I selected individual data points to highlight each location's line, making it easier to distinguish and follow its availability pattern across the five time periods (9 AM, 11 AM, 1 PM, 3 PM, and 5 PM). I hovered over the data points to collect the mean availability values and compared each location's highest and lowest values to measure the magnitude of its daily fluctuations. I also referred to the Study Space Reliability Scatterplot to compare these daily patterns with each location's overall availability variability.

### **Finding**
The results reveal two important patterns in seat availability throughout the day. First, all six study locations experience their lowest mean availability at 1 PM, followed by an increase later in the afternoon. Second, the magnitude of these changes varies considerably across locations, with some experiencing much larger fluctuations than others.

The 2nd Floor CS Study Lounge Quiet experiences the greatest daily fluctuations. Its mean availability drops from 70.53% at 9 AM to just 9.10% at 1 PM, a decrease of 61.43 percentage points, before recovering to 73.31% by 5 PM. Sandella Cafe follows a similar pattern, with availability decreasing from 80.01% at 9 AM to 26.19% at 1 PM, a decrease of 53.82 percentage points, before increasing to 85.93% by 5 PM. These results demonstrate that both locations experience substantial midday decreases followed by strong recoveries later in the day.

In contrast, the 1st Floor CS Study Lounge maintains the highest availability during the midday period, with 56.63% mean availability at 1 PM. It also experiences the smallest overall daily range at 28.85 percentage points, compared with 64.21 percentage points at the 2nd Floor Quiet Study Lounge and 59.74 percentage points at Sandella Cafe. This indicates that the 1st Floor CS Study Lounge maintains more consistent availability throughout the day.

Overall, seat availability generally decreases from the morning toward 1 PM and then increases again by 5 PM across all six locations. The 2nd Floor CS Study Lounge Quiet and Sandella Cafe experience the greatest daily changes, while the 1st Floor CS Study Lounge experiences the smallest changes and maintains the highest midday availability. Therefore, although the locations share a similar daily availability pattern, the extent of their fluctuations differs substantially.

### **Supporting Evidence**
![Temporal Availability Line Chart](Visualizations_4/temporal_line_chart_4.png)
**Figure 12.** Temporal Availability Line Chart showing mean seat availability across five time periods for the six study locations.

The following table summarizes the highest and lowest mean availability for each location across the five time periods. The daily range is calculated as the difference between the highest and lowest mean availability.

| Study Location | Highest Availability (%) | Lowest Availability (%) | Daily Range (percentage points) |
|:---|---:|---:|---:|
| Sandella Cafe | 85.93 | 26.19 | **59.74** |
| Lobby Area | 63.11 | 29.87 | 33.24 |
| 1st Floor CS Study Lounge | 85.48 | 56.63 | **28.85** |
| 2nd Floor Collaborative | 69.61 | 39.17 | 30.44 |
| 2nd Floor Quiet | 73.31 | 9.10 | **64.21** |
| 4th Floor Study Lounge | 71.41 | 42.23 | 29.18 |

### **Interpretation and Limitations**
The results suggest that the time of day is an important consideration when choosing a study location. Since all six locations experience their lowest mean availability at 1 PM, students looking for available seating around midday may benefit from considering locations with higher availability during that period, such as the 1st Floor CS Study Lounge. In contrast, locations such as the 2nd Floor Quiet Study Lounge and Sandella Cafe may be less dependable during midday due to their larger fluctuations in availability.

However, this analysis is based on average availability across the observed weekdays and time periods. These averages may not reflect the availability on every individual day, and the results do not establish why availability decreases around midday. Additionally, observations were collected at only five time periods per day, so changes occurring between those periods are not captured. The patterns identified may also differ outside the days and times included in the dataset.

## Finding 3: Do the Most Reliable Study Locations Remain Consistent Across Weekdays?

### **Analytical Question**
Do the study locations with the highest overall seat availability also maintain their advantage across individual weekdays, or does the best location for finding available seating depend on the day of the week?

### **Analytical Process**
I used the weekday filter to examine seat availability separately for each of the five weekdays. For each day, I hovered over the data points in the Study Space Reliability Scatterplot to view the mean availability for each location. I used the x-axis to compare mean availability and identify the locations with the highest and lowest values. I also referred to the quadrant labels to help interpret the locations' overall availability. Particular attention was given to the 1st Floor CS Study Lounge, which had the highest overall mean availability in the full dataset, to determine whether it maintained its advantage across individual weekdays. I recorded its mean availability for each day to compare how it changed throughout the week.

### **Finding**
The results show that the 1st Floor CS Study Lounge consistently maintains the highest mean seat availability across all five weekdays. Its mean availability was 69.43% on Monday, 69.22% on Tuesday, 66.09% on Wednesday, 74.37% on Thursday, and 80.11% on Friday. This indicates that its strong overall availability is not limited to a particular weekday, making it a consistently favorable study location throughout the observed week.

Although the 1st Floor CS Study Lounge remained the highest-availability location each day, its mean availability varied throughout the week. Availability was relatively similar from Monday through Wednesday before increasing on Thursday and reaching its highest level on Friday. This suggests that while the location consistently performs well compared with the other study spaces, the amount of available seating still changes depending on the weekday.

The lowest-availability location was also relatively consistent. The 2nd Floor CS Study Lounge Quiet had the lowest mean availability from Monday through Thursday, while the 1st Floor Lobby Area had the lowest mean availability on Friday. Overall, these results suggest that the 1st Floor CS Study Lounge maintains its advantage across weekdays, whereas the location with the least available seating can vary.

### **Supporting Evidence**
![Weekly Filter on Scatterplot](Visualizations_4/friday_scatterplot_4.png)
**Figure 13.** Study Space Reliability Scatterplot filtered to Friday, showing mean seat availability and variability across the six study locations.

The following table summarizes the locations with the highest and lowest mean availability for each weekday, along with the mean availability of the 1st Floor CS Study Lounge.

| Weekday | Highest Availability Location | Lowest Availability Location | 1st Floor CS Study Lounge Mean Availability (%) |
|:---|:---|:---|---:|
| Monday | 1st Floor CS Study Lounge | 2nd Floor Quiet | 69.43 |
| Tuesday | 1st Floor CS Study Lounge | 2nd Floor Quiet | 69.22 |
| Wednesday | 1st Floor CS Study Lounge | 2nd Floor Quiet | 66.09 |
| Thursday | 1st Floor CS Study Lounge | 2nd Floor Quiet | 74.37 |
| Friday | 1st Floor CS Study Lounge | 1st Floor Lobby | 80.11 |

### **Interpretation and Limitations**
The results suggest that the 1st Floor CS Study Lounge is a consistently favorable option for students looking for available seating throughout the week. Since it had the highest mean availability on all five weekdays, its overall advantage is not limited to a particular day. Students may therefore consider it a strong option regardless of the weekday, although its availability is still subject to change.

However, this analysis is based on a limited number of observations for each weekday, so the results may not represent longer-term availability patterns. Additionally, the dataset does not provide enough information to explain why the 1st Floor CS Study Lounge consistently has higher availability than the other locations. Factors such as the layout, surrounding activities, accessibility, or other environmental conditions may influence seat availability, but these factors were not examined in this analysis. Finally, weekday averages do not guarantee that the location will have the highest availability at every time of day or during every individual observation.

## Questions the Data Could Not Resolve
One question the data could not adequately resolve is why the 1st Floor CS Study Lounge consistently has higher mean seat availability than the other study locations. Although the analysis identified this location as having the highest mean availability across all five weekdays, the dataset does not provide enough information to explain the reasons behind this pattern.

Several factors could potentially influence seat availability, such as the physical layout of each study space, the types of activities taking place nearby, seating arrangements, accessibility, and student preferences. While the dataset includes measurements such as occupancy, noise level, and traffic level, it does not capture all the environmental and behavioral factors that may influence how students choose and use these spaces. Additionally, the observational data does not establish causal relationships between these factors and seat availability.

Further investigation could include collecting more detailed information about each study location, observing student usage patterns, and gathering feedback about students' study-space preferences. Collecting observations over a longer period would also help identify whether the patterns found in this analysis persist over time or change across different weeks or months. Furthermore, recording observations more frequently throughout the day, such as every hour instead of every two hours, could provide a more detailed understanding of how seat availability changes and capture fluctuations that may occur between the existing observation periods. These additional data could help explain why certain locations consistently have more available seating than others and provide a more comprehensive understanding of study-space usage.

# Task 3: Document the Evolution of Your Project
Along the process of our four assignments, our project narrowed from a broad question, "what makes a good study spot in the CDLRC", to a focused tool used for deciding where a student is most likely to find a seat, and when. Each part contributed to changed the next part. Pilot testing helped with simplifying what we recording, data preparation make it easy to compare location. The alternatives in assignment 2 introduced reliability as an attribute. Then, the evaluation in assignment 3 showed which interactions helped users and which got in the way. This section explain how each part of the project changed and why.

### Project Timeline Overview
| Stage | Questions | Data | Visualization Design | Cause of Change |
|:---|:---|:---|:---|:---|
| Assignment 1 | Four broad questions (availability, study quality, amenities, and study activites), refind after collection | 23 attributes across 14 locations, reduced to 8 attributes across 6 merged areas and 5 time slots | Hand sketches : radial clock, floor plans, calendar glyphs, circle matrix, heatmap, scatterplot | From pilot collection and the professor's feedback we revised it accordingly. Some important factors were due to limited time, duration it would take to collect data, and unneeded attributes. |
| Assignment 2 | Reliability, noise vs. seating, occupancy patterns, high vs low. traffic | weather merged in; capacity, occupancy rate, availability rate, day of week, and traffic level derived. ALso, data-entry errors were corrected | Heatmap, reliability scatterplot, and ranked bar charts, refined with hover, quadrants, and consistent colors | Exploratory analysis of the transformed dataset contributed towards theses changes. |
| Assignment 3 | Does temporal filtering improve reliability analysis? | Evaluation results from 12 participants | Static small multiples vs. interactive time drop down and hovering | Hypothesis-driven user study |
| Assignment 4 | Reliability, daily availability patterns, weekday consistency, Same transformed data set, aggregated by location, time, and weekday in the dashboard | Coordinated Streamlit dashboard with linked selection and weekday filter | Assignment 3 evaluation results contributed towards these adjustments

**Assignment 1: questions were shaped by what we could record.**
We wrote the original questions before collecting any data, and two of them were dependent on information we later stopped recording. The amentities question relied on attributes like nearby outlets, window access, and detialed seating types, which the pilot and professor feedback showed were too granular to record consistenly. We replaced it with a weather question because weather condition and temperature were still being collected. We also rewrote "studying quality" as "focused, distraction-free studying" so that it could be answered with measurable attributes (noise level and occupancy) instead of a personal judgment.

**Assignment 2: questions were shaped by what the data could answer**
Once we started exploring, we changed the questions again to match the attributes that actually supported analysis. The weather question became a comparison of high-traffic and low-traffic spaces, using a traffic level attribute we derived during data preparation. The distraction-free question also became a more testable relationship between noise and seat availability. The popularity question changed and included day of week once we derived that attribute from the data.

**Assignment 4: a more specific final focus**
The final dashboard centers on two questions: which locations are reliable for finding a seat, and how availability changes across times of day and weekdays. Our main visualization had been built, refind, and evaluated around these questions in Assignments 2 and 3. They're also the question that a student can act on more directly when choosing hwere to go. The noise and traffic questinos contribute to our understanding of the spaces in assignment 2, but the final dashboard doesn't use them.

### Evolution of Questions and Data

#### **How the Domain Questions Evolved**

| Assignment 1 (Original) | Assignment 1 (Refined After Collection) | Assignment 2 | Role in Assignment 4 | 
|:---|:---|:---|:---|
| Around a certain time, where are the most available spaces to study? | Which locations are the most reliable for finding open seating? Which study spaces are the most reliable for finding available space? | Main question is findings 1 and 3 (reliability scatterplot and weekday filter) |
| Which spaces provide the studying quality I want? | Which study spaces are best suited for focused, distraction-free studying? | Are the quietest study spaces also the hardest spaces to find a seat? | Explored in Assignment 2 (ranked bar charts), but was not added in the final dashboard |
| Which study spaces best fit different study activities? | How does the popularity of different stuyd spaces change? | How do occupancy patterns vary across location, time of day, and day of week | Main question: Findings 2 and 3 (temporal line chart, weekday filter), reframed around availability |

#### **How the Data Evolved**

Our initial data collection plan used 23 attributes, 14 locations, and hourly visits from 9AM to 6PM over five weekdays. The pilot collection on September 17, 2026 showed that this plan wasn’t workable. Covering every designated study spot on Floors 1 to 5 took one person about 30 minutes, and several attributes couldn’t be recorded consistently by both people collecting. Our professor also advised us to collect more observations and record fewer attributes. So we made the following revisions:

| Pilot Problem | Revision | Effect on the Data | 
|:---|:---|:---|
| We initially set location IDs for each location and having to cross-reference location IDs slowed down the collection process because we also wrote the IDs on a separate sheet | Instead we wrote location descriptions directly on the same collection sheet | This allowed faster collection with fewer errors of the wrong location ID |
| Students moved chairs between tables and areas | We merged adjacent areas into larger study area| Counts stayed stable unless chairs left a study area completely |
| Detailed seating types were hard to standardize | We replaced them with people count and open seating count | 23 attributes were reduced to 8 |
| Bookable study rooms, office hour areas, and floors three and five added little value | We removed them from the study due to the study rooms needing to be booked and only accessible to Computer Science students, the office hour areas being for the corresponding classes, and lastly the third and fifth floor had only one small study area | 14 locations were reduced to 6 open/shared zones |
| Hourly collection didn't fit into our schedules | We collected every other hour over more weeks | 5 fixed time slots (9AM, 11AM, 1PM, 3PM, 5PM) |

We also set observation rules to keep the collections consistent: chairs holding belongings counted as occupied unless there was an owner next to it, and couch capacity was based on the circles and stitched seat segments. These rules helped us produce consistent findings.

In assignment 2, we prepared the data in Pandas. We merged the weather and study data on date and time, then we derived the capacity, occupancy rate, availability rate, day of week, and traffic level. Checking capacity's summary statistics showed that there was an unusually high maximum for the 1st Floor CS Study Lonuge. We looked into it and fixed the data-entry typos. We also removed observations taken outside of the five final time slots and saved the result as `transformed_study_data.csv`.

The most notable of these transformations was availability rate. Raw open-seat counts can't be compared across areas of very different sizes. For example, ten open seats in a small area is different than ten open seats in a large hallway area. We divided open seats by capacity and put every location on the same 0-100% scale. This made the reliability scatterplot possible, because carping mean availability and its standard deviation across locations only makes sense with a common scale. Every chart in the final dashboard is built on this rate: `app.py` groups it by location (mean, standard deviation, and count) for the scatterplot, and by location and time for the line chart. Similarly, the day_of_week attribute we derived for the assignment 2 heatmap later became the basis for the assignment 4 weekday filter.

### Evolution of Visual Design

#### **Assignment 1: Sketching a Wide Variety of Encodings**
Before we had full data, our sketches looked at a wide range of forms: a radial clock for noise, floor plans with segmented bars and dot charts, calendar glphs for weather, a circle-xize matrix on floor plans, a heatmap, and scatterplot

[Radial Clock Noise Sketch](Visualizations_1/Average_dB_pie_colors.jpeg)
**Figure 14.** Assignment 1 radial clock sketch encoding average noise level by time of day for a single study space.
 
![Floor Plan Occupancy Sketch](Visualizations_1/Occupancy_and_Temporal_Data.jpeg)
**Figure 15.** Assignment 1 floor plan sketch embedding segmented occupancy bars inside 1st floor study areas.
 
![Circle Size Availability Sketch](Visualizations_1/DQ_2_Vis_Elizabeth.jpeg)
**Figure 16.** Assignment 1 matrix sketch using circle size on floor plans to encode seat availability rate.
 
![Refined Color Availability Sketch](Visualizations_1/DQ_2_Vis_Refined_Elizabeth.jpeg)
**Figure 17.** Assignment 1 refined sketch replacing circle size with color to encode seat availability rate.
 
![Heatmap Sketch](Visualizations_1/DQ_4_Vis_Elizabeth.jpeg)
**Figure 18.** Assignment 1 heatmap sketch of average occupancy across locations and times.

Three points from these sketches continued into later designed.
- Color and position over size: the refined availbility sketch (Figure 17) replaced circle size with color because availability differencs were hard to judge from just circle area. In assignment 2, we went further and replaecd the map with a scatterplot that encodes availability by position on a common scale.
- Aggregation and faceting: Many of our sketches could only shwo room room, one day, or even just one floor per drawing. We decided that aggregating observations and showing multiple views would scale better than drawing one view per oservation.
- Spatial context doesn't scale: The floor plan sketches gave useful context about where spaces are located, but each one was limited to a single floor and stuggled to show change across time slots. Since our questions depended on comparing six locations across five times, we moved toward using non-spatial charts.

#### **Assignment 2: Explorations and Alternatives**

Our exploratory plots ([notebook](Notebooks/Task_3_Data_Exploration.ipynb)) included an occupancy-over-time chart, a noise vs. availability scatterplot, traffic-level box plots, an an availability ranking bar chart. These plots showed the first real patterns in the data (look at Evolution of findings below) and suggested which chart forms suited our questions the best. We then built three alternative visualizations:

![Task 4 Heatmap](Visualizations_2/task4_vis1.png)
**Figure 19.** Assignment 2 heatmap of average occupancy rate by day of week and time of day, aggregated across all locations.
 
![Task 4 Reliability Scatterplot](Visualizations_2/task4_vis2.png)
**Figure 20.** Assignment 2 reliability scatterplot comparing mean availability rate with availability standard deviation for each location.
 
![Task 4 Ranked Bar Charts](Visualizations_2/task4_vis3.png)
**Figure 21.** Assignment 2 ranked bar charts comparing average noise level and average availability rate by location.

The heatmap gave a useful overview, but it combined all locations, so it couldn't show if individual spaces had different patterns. The reliability scatterplot was a completely new design that we had not created in assignment 1. It replaced the circle-sized map from Figure 16 with position on a common scale, and it added a second dimension which our other sketches didn't have, how much availability fluctuates. This became the core of the rest of our project.

In Task 6, we refined the scatterplot and the bar charts:
 
![Task 6 Refined Scatterplot](Visualizations_2/task_6_vis_2.png)
**Figure 22.** Assignment 2 refined reliability scatterplot with hover details and quadrant lines at the mean availability and mean variability.
 
![Task 6 Refined Bar Charts](Visualizations_2/task_6_vis_3.png)
**Figure 23.** Assignment 2 refined ranked bar charts with hover details and a consistent color for each location across both views.

Three refinements from this stage are in the final dashboard: hover details for exact values, quadrant reference lines for interpreting reliability, and on econsistent color per location across views.

#### **Assignment 3: Testing Temporal Filtering**

In assignment 3, we built an interactive Plotly version of the reliability scatterplot with time-of-day dropdown and hover tooltips. To make the comparison fair, we also converted the static version from a single aggregated view into six reliability views shown at the same time (look at Figures 7 and 8 from above). This step changed what the study was actually comparing, which is the static condition showing all times at once, while the interactive condition showed one time at a time. As the evaluation section explains, this difference turned out to be the most important result of the study.

#### **Assignment 4: Coordinated dashboard**

The final Streamlit dashboard (Figures 1 - 6) combines two coordinated views. Each element can be traced to an earlier design or evaluation result:

| Dashboard Element | Origin | How It Changed and Why |
|:---|:---|:---|
| Reliability scatter plot | Assignment 2, visualization 2 | Kept the mean vs. standard deviation design. Replaced the “Most Reliable” and “Least Reliable” labels with descriptive labels for all four quadrants, because assignment 3 participants struggled to interpret reliability. |
| Temporal availability line chart | Replaces the assignment 2 heatmap and the assignment 3 time dropdown | The heatmap merged all locations, and the dropdown hid all but one time. The line chart shows every location across all five times at once, and its connecting lines make change between times visible. |
| Consistent location colors | Assignment 2, task 6 bar charts | extend across two different chart types so users can match each location between views. |
| Linked location selection | New; recommended in the assignment 3 reflection | Clicking a location in either chart highlights it in both, so users can follow one space across both views. |
|Weekday filter | New; build on day_of_week from Assignment 2 | Filtering applies to weekdays, which sets the context for the analysis, rather than to time, which is the comparison itself. |
| Hover details with observation counts | Assignment 2 hover, extended | Counts show how many observations each average is based on, which matters once the weekday filter reduces the sample. |
| Clear Location Selection button | New | Restores full visibility after a selection. | 

Overall, our designs moved from many chart forms that each showed one part of the data to a smaller number of coordinated views that show the comparisons our questions require together.

### Evolution of Evaluation

#### **What We Tested**

Our evaluation question was whether temporal filtering improves users’ ability to analyze and compare seat availability reliability across times of day. We hypothesized that participants using the interactive visualization would finish faster with similar or greater accuracy. Twelve participants each completed one task set per condition, with groups counterbalanced by condition order and task set. The tasks were a quantitative difference task (estimating the availability gap between the most and least reliable locations at one time) and a temporal change task (deciding which of the two locations changed more between two times).

The pilot evaluation with two participants was itself an early finding: neither participant understood “reliability” as the visualization defined it, and neither realized the interactive version had a drop down and hover. We added short explanatory notes for both, explained verbally, and switched to four pre-configured Google Forms to reduce moderator errors.

#### **What We Found**

| Measure | Static | Interactive | 
|:---|---:|---:| 
| Mean accuracy | **70.8%** | 50.0% | 
| Quantitative difference task accuracy | **83.3%** | 41.7% | 
| Temporal change task accuracy | 58.3% | 58.3% | 
| Median completion time (s) | **107.5** | 134.0 | 
| Completion time standard deviation (s) | **48.9** | 80.7 | 
| Mean confidence (1–10) | **6.5** | 5.9 | 
| Mean difficulty (1–10) | 5.3 | 5.3 | 

![Mean Accuracy by Condition](Visualizations_3/mean_accuracy.png) 
**Figure 24.** Assignment 3 mean accuracy by visualization condition. 

![Task Accuracy by Condition](Visualizations_3/task_type_accuracy.png) 
**Figure 25.** Assignment 3 accuracy by analytical task and visualization condition. 

![Completion Time by Condition](Visualizations_3/completion_time.png) 
**Figure 26.** Assignment 3 task completion time by visualization condition. 

![Participant-Level Completion Time](Visualizations_3/participant_time.png) 
**Figure 27.** Assignment 3 completion time for each participant across both conditions.

The results ultimately didn’t support our hypothesis. Participants were less accurate, slower, and slightly less confident with the interactive visualization. The accuracy gap came almost entirely from the quantitative difference task, while the temporal change task was equally difficult in both conditions at 58.30%. Interactive completion times were also much more spread out, with several participants taking more than two minutes longer than they did with the static version.

#### **How the Results Shaped Assignment 4**

We did not take these results as “interaction is worse.” Instead, we determined that interaction that hides the information needed for a comparison makes the comparison harder. The dropdown forced participants to switch views and remember values from one time period while looking at another. The static version performed better because everything a participant needed to compare was visible at once. This principle guided our assignment 4 decisions:

| Assignment 3 Result | Assignment 4 Design Decision |
|:---|:---|
| Quantitative difference accuracy dropped from 83.3% (static) to 41.7% (interactive) when users had to switch between filtered views | Time is no longer a filter. The temporal line chart shows all five time periods at the same time. |
| Temporal change accuracy was only 58.3% in both conditions | The line chart's connecting lines show change between times directly instead of requiring users to compare separate views. |
| Interactive completion times were longer (159.1 s vs. 112.3 s mean) and more variable (SD 80.7 s vs. 48.9 s) | Linked selection and consistent colors let users follow one location across both charts without searching for it in each one. |
| Lower confidence (5.9 vs. 6.5) and repeated confusion about reliability | Four descriptive quadrant labels and a "How to use this dashboard" guide explain the encoding inside the dashboard. |
| Filtering itself was not the problem; hiding the compared values was | The weekday filter remains, because it narrows the analysis context without hiding times or locations. |

We also kept the study’s limitations in mind. With just twelve participants and only six locations, the results point to a design direction rather than prove that one design is better. The assignment 4 dashboard has not yet been formally evaluated, so whether these changes improve accuracy and speed remain yet to be tested.

# Task 4: Development Process and Individual Contributions

## Technical Challenges

### Challenge 1: Selecting Locations in the Temporal Line Chart

**Problem:** Selecting a study location in the temporal line chart was less intuitive than in the scatterplot. Users must click directly on one of a location's five markers, and clicking anywhere else along the connecting line does not select that location. Many users would naturally expect to click anywhere on a line.

**Why It Was Challenging:** The dashboard uses linked selection, so a location selected in one visualization should also be highlighted in the other. However, the temporal chart is made up of separate markers joined by lines, and Poltly's selection works on individual data points. The line segments between markers are not data points, so they cannot be selected. Making selection easier without selecting nearby points by accident was difficult.

**Approaches and Resolution:** I experimented with adjusting the chart's interaction settings to make selecting data points easier. In particular, I increased the click-distance setting to allow slightly more pointer movement while registering a click. However, this did not make the entire connecting line selectable. I also found that making the interaction more forgiving could increase the likelihood of accidentally selecting nearby points, especially when markers from different locations were close together. I ultimately retained point-based selection rather than introducing potentially inaccurate interactions. I also added instructions in the dashboard explaining that users should click a marker rather than the connecting line.

**Remaining Limitation:** 
Although increasing the click-distance setting made the interaction more forgiving, it did not allow users to select a location by clicking anywhere along its connecting line. Users must still click directly on one of the five markers to trigger linked selection. The dashboard instructions help communicate this requirement, but the selection behavior remains a limitation of the current implementation.

**What I Learned:** This experience showed me that making an interactive chart easier to use involves balancing accessibility and selection accuracy. Increasing interaction sensitivity does not necessarily improve the user experience if it also increases the likelihood of unintended selections.

**Supporting Evidence:**

The temporal visualization uses markers to represent the five individual time periods, with connecting lines showing changes in availability throughout the day. However, the chart's selection interaction is based on individual data points rather than the entire line. As a result, users must click directly on a marker to select a study location.

![Challenge 1 Pic 1](Visualizations_4/challenge_1_pic_1.png)

I experimented with the chart's interaction settings, including adjusting its hover behavior and click-distance configuration, to make selecting data points easier. However, these settings did not make the entire connecting line selectable. Increasing the sensitivity also risked making it easier to select nearby points unintentionally. I therefore retained point-based selection rather than introducing potentially inaccurate interactions. A technical clarification: hoverdistance=30 controls hover proximity, while clickDistance=10 controls the maximum pointer movement allowed for an interaction to count as a click. Neither directly expands the clickable area around a marker. Your marker size of 8 controls its displayed size.

![Challenge 1 Pic 2](Visualizations_4/challenge_1_pic_2.png)

![Challenge 1 Pic 3](Visualizations_4/challenge_1_pic_3.png)

Since the selection limitation remained, I added instructions to the dashboard explaining how users should interact with the temporal chart. This does not eliminate the limitation, but it helps users understand that they must select one of the five markers rather than the connecting line.

![Challenge 1 Pic 4](Visualizations_4/challenge_1_pic_4.png)

### Challenge 2: Maintaining Consistent Colors Across Visualizations
**Problem:** Another challenge was maintaining consistent colors and location ordering across the two visualizations. Initially, the same study location could appear in different colors in the scatterplot and temporal line chart. For example, the 2nd Floor CS Study Lounge Quiet appeared in one color in the scatterplot but a different color in the temporal chart. Additionally, the study locations appeared in different orders in the legends of the two charts. This made it more difficult to identify and follow the same location when comparing the visualizations.

**Why It Was Challenging:** The dashboard uses two separate Plotly charts, and relying on their default color assignments and category ordering did not guarantee consistency between them. Since both charts represent the same six study locations, differences in colors and legend ordering could cause confusion when interpreting the visualizations and following linked selections.

**Approaches and Resolution:** To address these issues, I created an explicit color mapping that assigns a specific color to each study location. I applied the same mapping to both visualizations using Plotly's color_discrete_map parameter. I also defined a shared location_order and applied it to both charts through the category_orders parameter. This ensured that each location retained the same color and appeared in the same order across both visualizations.

**What I Learned:** I learned that visual consistency across multiple charts should be explicitly controlled rather than relying on default chart behavior. Defining shared color mappings and category ordering makes it easier for users to recognize and follow the same categories across visualizations, reducing potential confusion when comparing information.

**Supporting Evidence:**

The original Study Space Reliability Scatterplot shows the initial color assignments and legend ordering before consistent mappings were implemented. The 1st Floor Sandella Cafe is selected to make its assigned color visible.

![Challenge 2 Scatterplot](Visualizations_4/challenge_line_chart_color.png)

The original Temporal Availability Line Chart shows the same selected study location. Comparing the two screenshots reveals that the location appeared in a different color and legend position across the visualizations, making it harder to follow the same location between charts.

![Challenge 2 Temporal Line Chart](Visualizations_4/challenge_scatterplot_color.png)

To resolve both inconsistencies, I defined a shared location_colors dictionary that assigns a specific color to each study location and a consistent location_order that determines how locations appear in the charts. I then applied these settings to both visualizations using Plotly's color_discrete_map and category_orders parameters. This ensures that each study location maintains the same color and appears in the same legend order across both charts, making it easier for users to identify and compare locations.

![Challenge 2 Pic 1](Visualizations_4/challenge_2_pic_1.png)

![Challenge 2 Pic 2](Visualizations_4/challenge_2_pic_2.png)

![Challenge 2 Pic 3](Visualizations_4/challenge_2_pic_3.png)

## Team Contributions

### Assignment 1
#### **Both (Pertains to Task 1)**
- Brainstormed the project idea
- Contributed together on project topic description, questions, and attributes
- Planned, executed, and collected notes on the pilot test
- Revised the post-pilot data dictionary
- Met with the professor to review our topic and attributes
- Created the final data dictionary
- Splitted data collection roughly 50/50 on Google Calendar (https://calendar.google.com/calendar/u/0?cid=YjE2YTU3M2UyNDFhZTBmNTMzMTZkODcwYTdhYjYzZDBlMDYwMmFlOTk1NTNkOTZmNWZkMWNkNzM3MWQ1NGFjZEBncm91cC5jYWxlbmRhci5nb29nbGUuY29t)
- Wrote about what the observe and why, four initial domain questions, and our proposed data collection process

#### **Michelle**
- Walked to each location and counted the number of chairs and collected information on the types of seatings
- Task 2 (Wrote about the pilot and data collection findings)
- Task 3 (Described the actual data collection process, limitaions & bias, abstraction & reflection process and initial domain questions)
- Task 5 (Created and described 3 sketches)
- Task 7 (Wrote about the collaboration process)

#### **Elizabeth**
- Task 2 (Revised the pilot and data collection findings)
- Task 3 (Revised the domain questions)
- Task 4 (Created 4 task abstractions)
- Task 5 (Created and described 3 sketches)
- Task 6 (Summarized the group's designs)

### Assignment 2
#### **Michelle**
- Task 3 (Revised some paragraphs)
- Task 4 (Implemented 1 visualization and described it)
- Task 5 (Wrote about 1 visualization that could benefit from interactions)
- Task 7 (Wrote about our current design)

#### **Elizabeth**
- Task 1 (Created improved questions)
- Task 2 (Cleaned and prepared the data)
- Task 3 (Created 4 exploratory visualizations and described their purposes)
- Task 4 (Implemented 2 visualizations and described them)
- Task 5 (Wrote about 2 visualizations that could benefit from interactions)
- Task 6 (Implemented interactions for 2 visualizations in iterations)

### Assignment 3
#### **Michelle**
- Task 2 (Created the counterbalancing plan, evaluation variables & measurements, script & evaluation plan, set up 4 Google Forms, organized participants and handled scheduling, and conducted the pilot test)
- Task 3 (Conducted the evaluation study and the write-up)

#### **Elizabeth**
- Task 1 (Implemented the static and interactive visualizations and created the write-up)
- Task 2 (Created the evaluation question, hypothesis, analytical task set and answers, evaluation variables & measurements, revised the script and evaluation plan)
- Task 3 (Revised the pilot evaluation summary)
- Task 4 (Cleaned and prepared the evaluation data, created visualizations for analysis, analyzed the findings, and discussed the evaluation question & hypothesis)
- Task 5 (Wrote the reflection and recommendations)

### Assignment 4
#### **Michelle**
- Task 3 (Wrote about the evolution of the project)
- Task 4 (Created the contributions)
- Extra Credit

#### **Elizabeth**
- Task 1 (Coded the final system, created the set-up and code instructions, and provided details on its functionalities and improvements)
- Task 2 (Wrote about 3 findings, analyzed the findings, and provided evidence)
- Task 4 (Wrote about the 2 technical challenges, provided evidence of challenges, and revised the contributions)



### I'm not sure what to do with these:

- Michelle added task details set up and headers 9/22
- Michelle worked on task 1. description of what's desired to observe and why. and four initial domain questions
- Elizabeth revised task 1 description 10/3
- Elizaeth revised task 1 domain questions 10/03
- E included  of task 1 data collection process 10/03
- E created task 1 initial data dictionary 10/03
- M added pilot collection and key findings and attributes and types 10/03
- Michelle added collection protocl and timing and pilot observations and issues found and revisions and professor consultation portions 10/03
- Michelle added task 2 and pilot collection data csv. - inspecific added location id issue, enclosed study rooms, movable furnitures, types of spaces, seating types, more reiviosn and professor consultation, notes and eddited attributes and added collection strategy 10/03
- E updated both data dictionaries
- M done task 3 and added data description and domain questions. dataset overview and collection process. limitations and biases. abstractions and process reflection. refined domain questions.
- M adjusted format
- E added cleaned data csv files.
- M added pics (first floor cs study pic, first floor in front of stairs area, 2nd floor study area, pictures)
- E revised task 2
- E revised 1st half of task 3 and domain questions
- E includede task 4
- M visualization 
- E visualization  + typo fixes
- E revised abstract task 2
- M summarized pictures Average dB pie colors.jpeg`,   **Reflection:**, differentiation, **Marks & Visual Channels:**, **Attributes Represented:** and same for .\Visualizations\Occupancy and Temporal Data.jpeg` and same for  `.\Visualizations\Occupancy and weather conditions.jpeg`
- M worked on collaboration process for task 7
-E fixed observation statement 10/04
- E uploaded more vis sketches and revised some questions
- E sketches and summary
- E embedded Michelle's sketches
- E revised sketch 1 + summary
- E task 6
- E revised task 1
- E added links to dataset
- E clean up
- E added task 7 notes for michelle
- M task 5 visualization sketches additions what the domain question it answers + reformat
- E prep hw 2 (10/23)
- E task 1 response
- E started task 2
- E transform data,  fixed inconsistent values, and saved the data
10/24
- E included description and reasoning behind data transformations
- E embedded tsak 2 file links
- E created first task 3 vis and updated file convention
- E added task 3 pic
- M exploratory analysis for task 1 revisit data and questions.  and added task 2 prepare the data
- M noise level vs seat availability data exploration code
- M prepare the data task 2 added smth
- M udpated exploratory vis + padding
- M explaination and what's seen in exploratory vis 2
- M explaination and what's seen in exploratory vis 1
- M added img + more code (10/25)
- M exploratory vis 3 info
- M added to ## Exploratory Visualization 1 and code for counfounding variable
- 10/25 M heatmap creation based off elizabeth's previous drawing for assignment1
- M # Task 4: Implement Visualization Alternatives ## Visualization #1 info
- E fixed csv file paths
- E embedded task 4 vis 1
- E created task 4 vis 2
- E added task 4 vis 2 descrip
- E created task 4 vis 3
- M added ‎Notebooks/Task_3_Data_Exploration.ipynb code
- 10/25 M added/edited to # Task 3: Explore the data ## Exploratory Visualization 1
- M added to exp vis 2 paragraph
- M update explaination of exploratory visualization 1
- Mupdate exp. vis. #2 answer 10/25
- E added task 5 vis 2 rationale
- E added vis 2 interaciton
- E updated vis 2 + more interactions 10/25
- E 11/6 interactive vis
- E static plots 11/6
- E included iterations for task 6 vis 2 10/25
- E included task 5 vis 3 explanation + reasoning
- M task 3 number 3 correct traffic understanding
- E tsak 6 vis 3 stuff
- M visualization images
- E format changes
- M exporatory vis 3 description
- E vis ref for task 3
- M heat map vis 1
- M interaction vis 1
- M Exploratory vis 4
- M seat availability code
- M exploratory vis 4 paragraph
- M task 7 current design paragraph
- 11/03 formatted file and included notes
11/06
- E fixed hvoer info 
- E made poitns smaller
- E included task 1 write up
- E added task 1 ref link
- E added package info
- E task 2 ideas
- end of 11/06
- M add import
- M study scripts
- E question hypothesis and tasks
- M text  msg to send
- E fix task 2 format + updatred task 2 question
- m participant counterbalancing organizaiton
- E revised static plot
- E more static vis fixes + updated interactive vis


## Extra Credit: Automated Reliability Clustering & Parameter Control
