# Task 1: Build Your Final Visual Analytics Interface

## Setup & Running Instructions

* **Prerequisites:** Python 3 and pip.
* **Data:** The dashboard uses `Data/transformed_study_data.csv`, located in the repository's `Data` folder.
* **Application:** The Streamlit dashboard is implemented in `Assignment_4/app.py`.
* **Installation & Execution:** Refer to [`Assignment_4/README.md`](Assignment_4/README.md) for detailed instructions on setting up the environment, installing dependencies, and running the dashboard locally.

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

# Task 2: Investigate Your Data and Report Findings

### Finding 1: Does Higher Seat Availability Correspond to More Consistent Availability Across Study Locations?

#### **Analytical Question**
Do study locations with higher average seat availability also provide more consistent availability, or do some locations experience substantial fluctuations despite having relatively high average availability?

#### **Analytical Process**
I used the Study Space Reliability Scatterplot with all weekdays selected to examine differences in seat availability and consistency across the six study locations. I hovered over each data point to collect its mean availability and standard deviation, then compared these measurements across locations. I also examined the locations' positions relative to the scatterplot's reference lines and quadrant labels to identify patterns between average availability and variability.

#### **Finding**
The results suggest that higher average seat availability does not necessarily correspond to greater variability, and that some locations offer a more dependable combination of availability and consistency than others.

The 1st Floor CS Study Lounge provides the clearest example. It had the highest mean availability (71.84%) and the lowest standard deviation (14.02 percentage points), indicating that its relatively high availability was also consistent across the observations.

However, the 1st Floor Sandella Cafe demonstrates that a moderate average availability does not necessarily mean availability is consistent. Although its mean availability was 56.16%, its standard deviation was 29.70 percentage points, indicating substantially greater fluctuations. Similarly, the 2nd Floor CS Study Lounge Quiet had both the lowest mean availability (40.41%) and highest standard deviation (31.73 percentage points).

These comparisons show that study locations differ not only in how many seats are available on average, but also in how predictable that availability is. In particular, the 1st Floor CS Study Lounge stands out as a location that combines high availability with relatively low variability.

#### **Supporting Evidence**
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

#### **Key Comparisons**

- **Highest availability and reliability:** The 1st Floor CS Study Lounge had the highest mean availability (71.84%) and lowest standard deviation (14.02), suggesting that it provided the most reliable seat availability among the six locations.
- **Lowest availability and reliability:** The 2nd Floor CS Study Lounge Quiet had the lowest mean availability (40.41%) and highest standard deviation (31.73), indicating that it had both lower average availability and less reliable, more fluctuating seat availability.
- **Moderate availability with lower reliability:** Sandella Cafe had a mean availability of 56.16%, but its standard deviation was 29.70. Despite having higher average availability than the Lobby Area and both 2nd Floor study lounges, its seat availability was considerably less consistent.
- **Similar average availability but different reliability:** Sandella Cafe and the 4th Floor Study Lounge had relatively similar mean availability (56.16% and 57.53%, respectively), but their standard deviations differed substantially (29.70 and 15.86). This demonstrates that similar average availability does not necessarily translate to similar reliability.

#### **Interpretation and Limitations**
The results suggest that students may benefit from considering both average availability and consistency when choosing a study location. A location with relatively high average availability may still experience substantial fluctuations, making available seating less predictable.

However, the analysis is descriptive and does not establish why availability differs between locations. Additionally, the observations cover a limited number of days and time periods, so the results may not represent longer-term patterns.

### Finding 2: How Does Seat Availability Change Throughout the Day Across Study Locations?

#### **Analytical Question**
How does seat availability change throughout the day at each study location, and which locations experience the greatest changes?

#### **Analytical Process**
I used the Temporal Availability Line Chart with all weekdays selected to examine how mean seat availability changes throughout the day across the six study locations. I selected individual data points to highlight each location's line, making it easier to distinguish and follow its availability pattern across the five time periods (9 AM, 11 AM, 1 PM, 3 PM, and 5 PM). I hovered over the data points to collect the mean availability values and compared each location's highest and lowest values to measure the magnitude of its daily fluctuations. I also referred to the Study Space Reliability Scatterplot to compare these daily patterns with each location's overall availability variability.

#### **Finding**
The results reveal two important patterns in seat availability throughout the day. First, all six study locations experience their lowest mean availability at 1 PM, followed by an increase later in the afternoon. Second, the magnitude of these changes varies considerably across locations, with some experiencing much larger fluctuations than others.

The 2nd Floor CS Study Lounge Quiet experiences the greatest daily fluctuations. Its mean availability drops from 70.53% at 9 AM to just 9.10% at 1 PM, a decrease of 61.43 percentage points, before recovering to 73.31% by 5 PM. Sandella Cafe follows a similar pattern, with availability decreasing from 80.01% at 9 AM to 26.19% at 1 PM, a decrease of 53.82 percentage points, before increasing to 85.93% by 5 PM. These results demonstrate that both locations experience substantial midday decreases followed by strong recoveries later in the day.

In contrast, the 1st Floor CS Study Lounge maintains the highest availability during the midday period, with 56.63% mean availability at 1 PM. It also experiences the smallest overall daily range at 28.85 percentage points, compared with 64.21 percentage points at the 2nd Floor Quiet Study Lounge and 59.74 percentage points at Sandella Cafe. This indicates that the 1st Floor CS Study Lounge maintains more consistent availability throughout the day.

Overall, seat availability generally decreases from the morning toward 1 PM and then increases again by 5 PM across all six locations. The 2nd Floor CS Study Lounge Quiet and Sandella Cafe experience the greatest daily changes, while the 1st Floor CS Study Lounge experiences the smallest changes and maintains the highest midday availability. Therefore, although the locations share a similar daily availability pattern, the extent of their fluctuations differs substantially.

#### **Supporting Evidence**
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

#### **Interpretation and Limitations**
The results suggest that the time of day is an important consideration when choosing a study location. Since all six locations experience their lowest mean availability at 1 PM, students looking for available seating around midday may benefit from considering locations with higher availability during that period, such as the 1st Floor CS Study Lounge. In contrast, locations such as the 2nd Floor Quiet Study Lounge and Sandella Cafe may be less dependable during midday due to their larger fluctuations in availability.

However, this analysis is based on average availability across the observed weekdays and time periods. These averages may not reflect the availability on every individual day, and the results do not establish why availability decreases around midday. Additionally, observations were collected at only five time periods per day, so changes occurring between those periods are not captured. The patterns identified may also differ outside the days and times included in the dataset.

### Finding 3: Do the Most Reliable Study Locations Remain Consistent Across Weekdays?

#### **Analytical Question**
Do the study locations with the highest overall seat availability also maintain their advantage across individual weekdays, or does the best location for finding available seating depend on the day of the week?

#### **Analytical Process**
I used the weekday filter to examine seat availability separately for each of the five weekdays. For each day, I hovered over the data points in the Study Space Reliability Scatterplot to view the mean availability for each location. I used the x-axis to compare mean availability and identify the locations with the highest and lowest values. I also referred to the quadrant labels to help interpret the locations' overall availability. Particular attention was given to the 1st Floor CS Study Lounge, which had the highest overall mean availability in the full dataset, to determine whether it maintained its advantage across individual weekdays. I recorded its mean availability for each day to compare how it changed throughout the week.

#### **Finding**
The results show that the 1st Floor CS Study Lounge consistently maintains the highest mean seat availability across all five weekdays. Its mean availability was 69.43% on Monday, 69.22% on Tuesday, 66.09% on Wednesday, 74.37% on Thursday, and 80.11% on Friday. This indicates that its strong overall availability is not limited to a particular weekday, making it a consistently favorable study location throughout the observed week.

Although the 1st Floor CS Study Lounge remained the highest-availability location each day, its mean availability varied throughout the week. Availability was relatively similar from Monday through Wednesday before increasing on Thursday and reaching its highest level on Friday. This suggests that while the location consistently performs well compared with the other study spaces, the amount of available seating still changes depending on the weekday.

The lowest-availability location was also relatively consistent. The 2nd Floor CS Study Lounge Quiet had the lowest mean availability from Monday through Thursday, while the 1st Floor Lobby Area had the lowest mean availability on Friday. Overall, these results suggest that the 1st Floor CS Study Lounge maintains its advantage across weekdays, whereas the location with the least available seating can vary.

#### **Supporting Evidence**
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

#### **Interpretation and Limitations**
The results suggest that the 1st Floor CS Study Lounge is a consistently favorable option for students looking for available seating throughout the week. Since it had the highest mean availability on all five weekdays, its overall advantage is not limited to a particular day. Students may therefore consider it a strong option regardless of the weekday, although its availability is still subject to change.

However, this analysis is based on a limited number of observations for each weekday, so the results may not represent longer-term availability patterns. Additionally, the dataset does not provide enough information to explain why the 1st Floor CS Study Lounge consistently has higher availability than the other locations. Factors such as the layout, surrounding activities, accessibility, or other environmental conditions may influence seat availability, but these factors were not examined in this analysis. Finally, weekday averages do not guarantee that the location will have the highest availability at every time of day or during every individual observation.

### Questions the Data Could Not Resolve
One question the data could not adequately resolve is why the 1st Floor CS Study Lounge consistently has higher mean seat availability than the other study locations. Although the analysis identified this location as having the highest mean availability across all five weekdays, the dataset does not provide enough information to explain the reasons behind this pattern.

Several factors could potentially influence seat availability, such as the physical layout of each study space, the types of activities taking place nearby, seating arrangements, accessibility, and student preferences. While the dataset includes measurements such as occupancy, noise level, and traffic level, it does not capture all the environmental and behavioral factors that may influence how students choose and use these spaces. Additionally, the observational data does not establish causal relationships between these factors and seat availability.

Further investigation could include collecting more detailed information about each study location, observing student usage patterns, and gathering feedback about students' study-space preferences. Collecting observations over a longer period would also help identify whether the patterns found in this analysis persist over time or change across different weeks or months. Furthermore, recording observations more frequently throughout the day, such as every hour instead of every two hours, could provide a more detailed understanding of how seat availability changes and capture fluctuations that may occur between the existing observation periods. These additional data could help explain why certain locations consistently have more available seating than others and provide a more comprehensive understanding of study-space usage.

# Task 3: Document the Evolution of Your Project

Mention somewhere how we incorporated a similar version of Exploratory Visualization #1 from Assignment 2 into the final system (AKA the temporal line chart part of the new system) to better support the scatterplot

# Task 4: Development Process and Individual Contributions

### Technical Challenges

### Challenge 1: Selecting Locations in the Temporal Line Chart
**Problem:** One challenge involved selecting study locations in the temporal line chart. Users need to click directly on one of the five data points (markers) to select a location. Clicking elsewhere along the connecting line does not select that location. This made the interaction less intuitive because users might naturally expect to click anywhere on a line.

**Why It Was Challenging:** The dashboard uses linked selection, meaning a location selected in one visualization should also be highlighted in the other. However, the temporal chart uses separate markers connected by lines, and its selection behavior is based on individual data points. Making selection easier without causing unintended selections of nearby points was difficult.

**Approaches and Resolution:** I experimented with adjusting the chart's interaction settings to make selecting data points easier. In particular, I increased the click-distance setting to allow slightly more pointer movement while registering a click. However, this did not make the entire connecting line selectable. I also found that making the interaction more forgiving could increase the likelihood of accidentally selecting nearby points, especially when markers from different locations were close together. I ultimately retained point-based selection rather than introducing potentially inaccurate interactions. I also added instructions in the dashboard explaining that users should click a marker rather than the connecting line.

**Remaining Limitation:** 
Although increasing the click-distance setting made the interaction more forgiving, it did not allow users to select a location by clicking anywhere along its connecting line. Users must still click directly on one of the five markers to trigger linked selection. The dashboard instructions help communicate this requirement, but the selection behavior remains a limitation of the current implementation.

**What I Learned:** This experience showed me that making an interactive chart easier to use involves balancing accessibility and selection accuracy. Increasing interaction sensitivity does not necessarily improve the user experience if it also increases the likelihood of unintended selections.

**Supporting Evidence:**
![Challenge 1 Pic 1](Visualizations_4/challenge_1_pic_1.png)
The temporal visualization uses markers to represent the five individual time periods, with connecting lines showing changes in availability throughout the day. However, the chart's selection interaction is based on individual data points rather than the entire line. As a result, users must click directly on a marker to select a study location.

![Challenge 1 Pic 2](Visualizations_4/challenge_1_pic_2.png)
![Challenge 1 Pic 3](Visualizations_4/challenge_1_pic_3.png)
I experimented with the chart's interaction settings, including adjusting its hover behavior and click-distance configuration, to make selecting data points easier. However, these settings did not make the entire connecting line selectable. Increasing the sensitivity also risked making it easier to select nearby points unintentionally. I therefore retained point-based selection rather than introducing potentially inaccurate interactions. A technical clarification: hoverdistance=30 controls hover proximity, while clickDistance=10 controls the maximum pointer movement allowed for an interaction to count as a click. Neither directly expands the clickable area around a marker. Your marker size of 8 controls its displayed size.

![Challenge 1 Pic 4](Visualizations_4/challenge_1_pic_4.png)
Since the selection limitation remained, I added instructions to the dashboard explaining how users should interact with the temporal chart. This does not eliminate the limitation, but it helps users understand that they must select one of the five markers rather than the connecting line.

### Challenge 2: Maintaining Consistent Colors Across Visualizations
**Problem:** Another challenge was maintaining consistent colors and location ordering across the two visualizations. Initially, the same study location could appear in different colors in the scatterplot and temporal line chart. For example, the 2nd Floor CS Study Lounge Quiet appeared in one color in the scatterplot but a different color in the temporal chart. Additionally, the study locations appeared in different orders in the legends of the two charts. This made it more difficult to identify and follow the same location when comparing the visualizations.

**Why It Was Challenging:** The dashboard uses two separate Plotly charts, and relying on their default color assignments and category ordering did not guarantee consistency between them. Since both charts represent the same six study locations, differences in colors and legend ordering could cause confusion when interpreting the visualizations and following linked selections.

**Approaches and Resolution:** To address these issues, I created an explicit color mapping that assigns a specific color to each study location. I applied the same mapping to both visualizations using Plotly's color_discrete_map parameter. I also defined a shared location_order and applied it to both charts through the category_orders parameter. This ensured that each location retained the same color and appeared in the same order across both visualizations.

**What I Learned:** I learned that visual consistency across multiple charts should be explicitly controlled rather than relying on default chart behavior. Defining shared color mappings and category ordering makes it easier for users to recognize and follow the same categories across visualizations, reducing potential confusion when comparing information.

**Supporting Evidence:**
![Challenge 2 Scatterplot](Visualizations_4/challenge_line_chart_color.png)
The original Study Space Reliability Scatterplot shows the initial color assignments and legend ordering before consistent mappings were implemented. The 1st Floor Sandella Cafe is selected to make its assigned color visible.

![Challenge 2 Temporal Line Chart](Visualizations_4/challenge_scatterplot_color.png)
The original Temporal Availability Line Chart shows the same selected study location. Comparing the two screenshots reveals that the location appeared in a different color and legend position across the visualizations, making it harder to follow the same location between charts.

![Challenge 2 Pic 1](Visualizations_4/challenge_2_pic_1.png)
![Challenge 2 Pic 2](Visualizations_4/challenge_2_pic_2.png)
![Challenge 2 Pic 3](Visualizations_4/challenge_2_pic_3.png)
To resolve both inconsistencies, I defined a shared location_colors dictionary that assigns a specific color to each study location and a consistent location_order that determines how locations appear in the charts. I then applied these settings to both visualizations using Plotly's color_discrete_map and category_orders parameters. This ensures that each study location maintains the same color and appears in the same legend order across both charts, making it easier for users to identify and compare locations.

### Team Contributions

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
