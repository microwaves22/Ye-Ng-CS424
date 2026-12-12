# CDRLC Study Space Analysis Dashboard

## Overview

This project is an interactive Streamlit dashboard that explores seat availability and consistency across six study locations in UIC's CDRLC building. This README contains the setup instructions followed by the full Assignment 4 report (Tasks 1-4 and the extra credit).

The dashboard includes:
- **Study Space Reliability:** Compares average seat availability and variability across study locations.
- **Availability Throughout the Day:** Examines how seat availability changes across five time periods.
- **Weekday Filter:** Allows users to examine a specific weekday or all weekdays.
- **Linked Selection:** Selecting a location in either visualization highlights the same location in both charts.
- **Automated Reliability Clustering (Extra Credit):** Groups the six locations with K-Means on mean availability and variability, and shows cluster centroids, a summary table, and a silhouette score.
- **Parameter Control:** Sidebar controls for the number of clusters (k = 2–4), the clustering features, and feature standardization.

## Requirements

- Python 3
- pip (Python package installer)

## Project Structure

Make sure the project files are organized as follows:

```text
Your-Project-Repository/
├── Data/
│   └── transformed_study_data.csv
└── Assignment_4/
    ├── app.py
    ├── requirements.txt
    └── README.md
```

**Important:** The dataset must remain in the `Data` folder at the repository root.

## Installation and Setup

### 1. Clone the Repository

If you have not already downloaded the repository, clone it using:

```bash
git clone https://github.com/microwaves22/Ye-Ng-CS424.git
```

### 2. Navigate to the Assignment_4 Directory

```bash
cd Ye-Ng-CS424/Assignment_4
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

<!-- if this doesn't work then do python -m venv .venv -->

### 4. Activate the Virtual Environment

For macOS/Linux:

```bash
source .venv/bin/activate
```

For Windows:

```bash
.venv\Scripts\activate
```
<!-- activated with .\.venv\Scripts\Activate.ps1 -->

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Dashboard

Make sure you are inside the `Assignment_4` directory and your virtual environment is activated.

Run the following command:

```bash
streamlit run app.py
```

The dashboard will automatically open in your default web browser. If it does not, open the local URL displayed in your terminal, typically:

```text
http://localhost:8501
```

To stop the application, press `Ctrl + C` in the terminal.

## Technologies Used

- Python
- Streamlit
- Pandas
- Plotly
- Scikit-learn

---

# Task 1: Build Your Final Visual Analytics Interface

## Setup & Running Instructions

* **Prerequisites:** Python 3 and pip.
* **Data:** The dashboard uses [`Data/transformed_study_data.csv`](../Data/transformed_study_data.csv), located in the repository's `Data` folder. The notebook that produced it is [`Notebooks/Task_2_Data_Prep.ipynb`](../Notebooks/Task_2_Data_Prep.ipynb).
* **Application:** The Streamlit dashboard is implemented in [`Assignment_4/app.py`](app.py).
* **Installation & Execution:** See the *Installation and Setup* and *Running the Dashboard* sections at the top of this README for setting up the environment, installing dependencies, and running the dashboard locally.

## Multiple Visualizations

The final dashboard includes two complementary visualizations:

- **Study Space Reliability Scatterplot:** Compares the mean seat availability and variability in seat availability across the six study locations. This helps identify which locations have consistently high or low seat availability and which experience greater fluctuations.

- **Temporal Availability Line Chart:** Displays mean seat availability across five time periods (9 AM, 11 AM, 1 PM, 3 PM, and 5 PM). This helps users examine temporal patterns, identify changes in availability throughout the day, and compare these patterns across locations.

Together, these visualizations provide two perspectives on study-space availability: overall reliability across locations and temporal changes throughout the day.

![Reliability Scatterplot](../Visualizations_4/reliability_scatterplot_4.png)
**Figure 1.** Study Space Reliability Scatterplot comparing mean seat availability and variability across the six study locations.

![Temporal Availability Line Chart](../Visualizations_4/temporal_line_chart_4.png)
**Figure 2.** Temporal Availability Line Chart showing mean seat availability across five time periods for the six study locations.

## Coordinated Interaction

The dashboard implements linked selection between the two visualizations. When a user clicks a location in either chart, that location remains highlighted in both visualizations, while the other locations become less visible. Clicking the selected location again or using the "Clear Location Selection" button restores all locations to full visibility.

This allows users to follow the same study location across both visualizations and compare its overall reliability with its temporal availability patterns.

![Coordinated Scatterplot](../Visualizations_4/coordinated_scatterplot_4.png)
**Figure 3.** Coordinated location selection highlighting the same study location in the Study Space Reliability Scatterplot.

![Coordinated Line Chart](../Visualizations_4/coordinated_line_chart_4.png)
**Figure 4.** Coordinated location selection highlighting the same study location in the Temporal Availability Line Chart.

## Meaningful Interactions

The dashboard provides additional interactions to support data exploration:

- **Weekday Filter:** Allows users to select a specific weekday or view all weekdays. Both visualizations update based on the selected filter, allowing users to compare availability patterns across different days.
- **Hover Details:** Displays additional information when users hover over data points, including mean availability, variability, time of day, and observation counts.
- **Clear Location Selection:** Allows users to restore all locations to full visibility after selecting a location.

![Weekly Filter on Scatterplot](../Visualizations_4/friday_scatterplot_4.png)
**Figure 5.** Weekday filter on Friday applied to the Study Space Reliability Scatterplot.

![Weekly Filter on Line Chart](../Visualizations_4/friday_line_chart_4.png)
**Figure 6.** Weekday filter on Friday applied to the Temporal Availability Line Chart.

## New Functionality Beyond Assignment 3

Assignment 4 builds on the visualizations developed in previous assignments by integrating them into a single interactive Streamlit dashboard focused on study-space availability and reliability. While the earlier assignments focused on developing and evaluating individual visualizations, the final dashboard combines these views into a more comprehensive tool for exploring seat availability across study locations and throughout the day.

The dashboard also introduces new functionality, including coordinated location selection, a clear selection button, and a weekday filter. Coordinated selection allows users to highlight the same location in both visualizations, while the clear button restores all locations to full visibility. Unlike Assignment 3, which displayed averages across all weekdays, the new filter allows users to examine availability patterns for individual weekdays. Together, these additions provide a more flexible and connected way to compare study-space reliability and availability across locations, times, and weekdays. The dashboard also includes an automated K-Means reliability clustering view, which is documented in the Extra Credit section.

## Assignment 3 Evaluation-Driven Refinements

The Assignment 3 evaluation revealed opportunities to improve how users interpret and compare information in the visualizations. Participants achieved higher overall accuracy with the static visualization (70.8%) than with the interactive visualization (50.0%). Looking specifically at the task of identifying quantitative differences, participants achieved 83.3% accuracy with the static visualization and 41.7% with the interactive visualization. These results suggested that navigating between views and interpreting the interactive visualizations may have made comparisons more difficult. In response, Assignment 4 brings the visualizations together in one dashboard, displays all five time periods simultaneously in the temporal line chart, and adds quadrant labels to provide clearer context for interpreting the reliability scatterplot. These changes are intended to make comparisons across locations and time periods more direct and easier to understand.

The evaluation also showed that participants took longer to complete tasks with the interactive visualization (159.1 seconds on average, compared to 112.3 seconds for the static visualization) and reported slightly lower confidence (5.9 compared to 6.5). This highlighted an opportunity to make exploration more straightforward and reduce the effort required to compare information across views. Assignment 4 addresses this through linked location selection, allowing users to follow the same study location across both visualizations without having to independently identify it in each chart. This creates a more connected exploration experience and helps users relate overall study-space reliability to availability patterns throughout the day.

## Before
![Static Visualization From Assignment 3](../Visualizations_4/static_3.png)
**Figure 7.** Assignment 3 original static visualization with no coordination between views.

![Interactive Visualization From Assignment 3](../Visualizations_4/interactive_3.png)
**Figure 8.** Assignment 3 original interactive visualization with no coordination between views.

## After
![Reliability Scatterplot](../Visualizations_4/reliability_scatterplot_4.png)
**Figure 9.** Assignment 4 Study Space Reliability Scatterplot showing mean seat availability and variability across the six study locations, coordinated with the line chart.

![Temporal Availability Line Chart](../Visualizations_4/temporal_line_chart_4.png)
**Figure 10.** Assignment 4 Temporal Availability Line Chart showing mean seat availability across five time periods, coordinated with the scatterplot.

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
![Reliability Scatterplot](../Visualizations_4/reliability_scatterplot_4.png)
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
![Temporal Availability Line Chart](../Visualizations_4/temporal_line_chart_4.png)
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
![Weekly Filter on Scatterplot](../Visualizations_4/friday_scatterplot_4.png)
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
Over the course of our four assignments, our project narrowed from a broad question, "what makes a good study spot in the CDRLC?", to a focused tool for deciding where a student is most likely to find a seat, and when. Each part contributed to changing the next. Pilot testing helped us simplify what we recorded, and data preparation made it easy to compare locations. The alternatives in Assignment 2 introduced reliability as an attribute. Then, the evaluation in Assignment 3 showed which interactions helped users and which got in the way. This section explains how each part of the project changed and why.

### Project Timeline Overview
| Stage | Questions | Data | Visualization Design | Cause of Change |
|:---|:---|:---|:---|:---|
| Assignment 1 | Four broad questions (availability, study quality, amenities, and study activities), refined after collection | 23 attributes across 14 locations, reduced to 8 attributes across 6 merged areas and 5 time slots | Hand sketches: radial clock, floor plans, calendar glyphs, circle matrix, heatmap, scatterplot | Pilot collection and the professor's feedback. Some important factors were dropped due to limited time, the duration it would take to collect data, and unneeded attributes. |
| Assignment 2 | Reliability, noise vs. seating, occupancy patterns, high vs. low traffic | Weather merged in; capacity, occupancy rate, availability rate, day of week, and traffic level derived. Data-entry errors were also corrected | Heatmap, reliability scatterplot, and ranked bar charts, refined with hover, quadrants, and consistent colors | Exploratory analysis of the transformed dataset contributed to these changes. |
| Assignment 3 | Does temporal filtering improve reliability analysis? | Evaluation results from 12 participants | Static small multiples vs. interactive time dropdown and hovering | Hypothesis-driven user study |
| Assignment 4 | Reliability, daily availability patterns, weekday consistency | Same transformed dataset, aggregated by location, time, and weekday in the dashboard | Coordinated Streamlit dashboard with linked selection and weekday filter | Assignment 3 evaluation results contributed to these adjustments |

**Assignment 1: questions were shaped by what we could record.**
We wrote the original questions before collecting any data, and two of them depended on information we later stopped recording. The amenities question relied on attributes like nearby outlets, window access, and detailed seating types, which the pilot and professor feedback showed were too granular to record consistently. We replaced it with a weather question because weather condition and temperature were still being collected. We also rewrote "studying quality" as "focused, distraction-free studying" so that it could be answered with measurable attributes (noise level and occupancy) instead of a personal judgment.

**Assignment 2: questions were shaped by what the data could answer.**
Once we started exploring, we changed the questions again to match the attributes that actually supported analysis. The weather question became a comparison of high-traffic and low-traffic spaces, using a traffic level attribute we derived during data preparation. The distraction-free question also became a more testable relationship between noise and seat availability. The popularity question changed to include day of week once we derived that attribute from the data.

**Assignment 4: a more specific final focus.**
The final dashboard centers on two questions: which locations are reliable for finding a seat, and how availability changes across times of day and weekdays. Our main visualizations had been built, refined, and evaluated around these questions in Assignments 2 and 3. They are also the questions a student can act on most directly when choosing where to go. The noise and traffic questions contributed to our understanding of the spaces in Assignment 2, but the final dashboard doesn't use them.

### Evolution of Questions and Data

#### **How the Domain Questions Evolved**

| Assignment 1 (Original) | Assignment 1 (Refined After Collection) | Assignment 2 | Role in Assignment 4 |
|:---|:---|:---|:---|
| Around a certain time, where are the most available spaces to study? | Which locations are the most reliable for finding open seating? | Which study spaces are the most reliable for finding available space? | Main question: Findings 1 and 3 (reliability scatterplot and weekday filter) |
| Which spaces provide the studying quality I want? | Which study spaces are best suited for focused, distraction-free studying? | Are the quietest study spaces also the hardest spaces to find a seat? | Explored in Assignment 2 (ranked bar charts), but not included in the final dashboard |
| Which study spaces best fit different study activities? | How does the popularity of different study spaces change? | How do occupancy patterns vary across location, time of day, and day of week? | Main question: Findings 2 and 3 (temporal line chart, weekday filter), reframed around availability |

#### **How the Data Evolved**

Our initial data collection plan used 23 attributes, 14 locations, and hourly visits from 9AM to 6PM over five weekdays. The pilot collection on September 17, 2026 showed that this plan wasn’t workable. Covering every designated study spot on Floors 1 to 5 took one person about 30 minutes, and several attributes couldn’t be recorded consistently by both people collecting. Our professor also advised us to collect more observations and record fewer attributes. So we made the following revisions:

| Pilot Problem | Revision | Effect on the Data |
|:---|:---|:---|
| We initially set location IDs for each location, and cross-referencing them slowed down collection because we also wrote the IDs on a separate sheet | Instead we wrote location descriptions directly on the same collection sheet | This allowed faster collection with fewer errors from the wrong location ID |
| Students moved chairs between tables and areas | We merged adjacent areas into larger study areas | Counts stayed stable unless chairs left a study area completely |
| Detailed seating types were hard to standardize | We replaced them with people count and open seating count | 23 attributes were reduced to 8 |
| Bookable study rooms, office hour areas, and floors three and five added little value | We removed them from the study because study rooms needed to be booked and were only accessible to Computer Science students, office hour areas were for the corresponding classes, and the third and fifth floors had only one small study area each | 14 locations were reduced to 6 open/shared zones |
| Hourly collection didn't fit into our schedules | We collected every other hour over more weeks | 5 fixed time slots (9AM, 11AM, 1PM, 3PM, 5PM) |

We also set observation rules to keep the collections consistent: chairs holding belongings counted as occupied unless there was an owner next to them, and couch capacity was based on the circles and stitched seat segments. These rules helped us produce consistent findings.

In Assignment 2, we prepared the data in Pandas ([`Notebooks/Task_2_Data_Prep.ipynb`](../Notebooks/Task_2_Data_Prep.ipynb)). We merged the weather and study data on date and time, then derived the capacity, occupancy rate, availability rate, day of week, and traffic level. Checking capacity's summary statistics showed an unusually high maximum for the 1st Floor CS Study Lounge. We looked into it and fixed the data-entry typos. We also removed observations taken outside of the five final time slots and saved the result as [`transformed_study_data.csv`](../Data/transformed_study_data.csv).

The most notable of these transformations was availability rate. Raw open-seat counts can't be compared across areas of very different sizes. For example, ten open seats in a small area is different than ten open seats in a large hallway area. We divided open seats by capacity and put every location on the same 0-100% scale. This made the reliability scatterplot possible, because comparing mean availability and its standard deviation across locations only makes sense with a common scale. Every chart in the final dashboard is built on this rate: `app.py` groups it by location (mean, standard deviation, and count) for the scatterplot, and by location and time for the line chart. Similarly, the day_of_week attribute we derived for the Assignment 2 heatmap later became the basis for the Assignment 4 weekday filter.

### Evolution of Visual Design

#### **Assignment 1: Sketching a Wide Variety of Encodings**
Before we had full data, our sketches looked at a wide range of forms: a radial clock for noise, floor plans with segmented bars and dot charts, calendar glyphs for weather, a circle-size matrix on floor plans, a heatmap, and a scatterplot.

![Radial Clock Noise Sketch](../Visualizations_1/Average_dB_pie_colors.jpeg)
**Figure 14.** Assignment 1 radial clock sketch encoding average noise level by time of day for a single study space.

![Floor Plan Occupancy Sketch](../Visualizations_1/Occupancy_and_Temporal_Data.jpeg)
**Figure 15.** Assignment 1 floor plan sketch embedding segmented occupancy bars inside 1st floor study areas.

![Circle Size Availability Sketch](../Visualizations_1/DQ_2_Vis_Elizabeth.jpeg)
**Figure 16.** Assignment 1 matrix sketch using circle size on floor plans to encode seat availability rate.

![Refined Color Availability Sketch](../Visualizations_1/DQ_2_Vis_Refined_Elizabeth.jpeg)
**Figure 17.** Assignment 1 refined sketch replacing circle size with color to encode seat availability rate.

![Heatmap Sketch](../Visualizations_1/DQ_4_Vis_Elizabeth.jpeg)
**Figure 18.** Assignment 1 heatmap sketch of average occupancy across locations and times.

Three points from these sketches continued into later designs.
- Color and position over size: the refined availability sketch (Figure 17) replaced circle size with color because availability differences were hard to judge from just circle area. In Assignment 2, we went further and replaced the map with a scatterplot that encodes availability by position on a common scale.
- Aggregation and faceting: Many of our sketches could only show one room, one day, or even just one floor per drawing. We decided that aggregating observations and showing multiple views would scale better than drawing one view per observation.
- Spatial context doesn't scale: The floor plan sketches gave useful context about where spaces are located, but each one was limited to a single floor and struggled to show change across time slots. Since our questions depended on comparing six locations across five times, we moved toward using non-spatial charts.

#### **Assignment 2: Explorations and Alternatives**

Our exploratory plots ([notebook](../Notebooks/Task_3_Data_Exploration.ipynb)) included an occupancy-over-time chart, a noise vs. availability scatterplot, traffic-level box plots, and an availability ranking bar chart. These plots showed the first real patterns in the data (see Evolution of Findings below) and suggested which chart forms suited our questions best. We then built three alternative visualizations:

![Task 4 Heatmap](../Visualizations_2/task4_vis1.png)
**Figure 19.** Assignment 2 heatmap of average occupancy rate by day of week and time of day, aggregated across all locations.

![Task 4 Reliability Scatterplot](../Visualizations_2/task4_vis2.png)
**Figure 20.** Assignment 2 reliability scatterplot comparing mean availability rate with availability standard deviation for each location.

![Task 4 Ranked Bar Charts](../Visualizations_2/task4_vis3.png)
**Figure 21.** Assignment 2 ranked bar charts comparing average noise level and average availability rate by location.

The heatmap gave a useful overview, but it combined all locations, so it couldn't show whether individual spaces had different patterns. The reliability scatterplot was a completely new design that we had not created in Assignment 1. It replaced the circle-sized map from Figure 16 with position on a common scale, and it added a second dimension that our other sketches didn't have: how much availability fluctuates. This became the core of the rest of our project.

In Task 6, we refined the scatterplot and the bar charts:

![Task 6 Refined Scatterplot](../Visualizations_2/task_6_vis_2.png)
**Figure 22.** Assignment 2 refined reliability scatterplot with hover details and quadrant lines at the mean availability and mean variability.

![Task 6 Refined Bar Charts](../Visualizations_2/task_6_vis_3.png)
**Figure 23.** Assignment 2 refined ranked bar charts with hover details and a consistent color for each location across both views.

Three refinements from this stage are in the final dashboard: hover details for exact values, quadrant reference lines for interpreting reliability, and one consistent color per location across views.

#### **Assignment 3: Testing Temporal Filtering**

In Assignment 3, we built an interactive Plotly version of the reliability scatterplot with a time-of-day dropdown and hover tooltips. To make the comparison fair, we also converted the static version from a single aggregated view into six reliability views shown at the same time (see Figures 7 and 8 above). This step changed what the study was actually comparing: the static condition showed all times at once, while the interactive condition showed one time at a time. As the evaluation section explains, this difference turned out to be the most important result of the study.

#### **Assignment 4: Coordinated dashboard**

The final Streamlit dashboard (Figures 1 - 6) combines two coordinated views. Each element can be traced to an earlier design or evaluation result:

| Dashboard Element | Origin | How It Changed and Why |
|:---|:---|:---|
| Reliability scatterplot | Assignment 2, visualization 2 | Kept the mean vs. standard deviation design. Replaced the “Most Reliable” and “Least Reliable” labels with descriptive labels for all four quadrants, because Assignment 3 participants struggled to interpret reliability. |
| Temporal availability line chart | Replaces the Assignment 2 heatmap and the Assignment 3 time dropdown | The heatmap merged all locations, and the dropdown hid all but one time. The line chart shows every location across all five times at once, and its connecting lines make change between times visible. |
| Consistent location colors | Assignment 2, task 6 bar charts | Extended across two different chart types so users can match each location between views. |
| Linked location selection | New; motivated by the Assignment 3 reflection | Clicking a location in either chart highlights it in both, so users can follow one space across both views. |
| Weekday filter | New; builds on day_of_week from Assignment 2 | Filtering applies to weekdays, which set the context for the analysis, rather than to time, which is the comparison itself. |
| Hover details with observation counts | Assignment 2 hover, extended | Counts show how many observations each average is based on, which matters once the weekday filter reduces the sample. |
| Clear Location Selection button | New | Restores full visibility after a selection. |

Overall, our designs moved from many chart forms that each showed one part of the data to a smaller number of coordinated views that show the comparisons our questions require together.

### Evolution of Evaluation

#### **What We Tested**

Our evaluation question was whether temporal filtering improves users’ ability to analyze and compare seat availability reliability across times of day. We hypothesized that participants using the interactive visualization would finish faster with similar or greater accuracy. Twelve participants each completed one task set per condition, with groups counterbalanced by condition order and task set. The tasks were a quantitative difference task (estimating the availability gap between the most and least reliable locations at one time) and a temporal change task (deciding which of the two locations changed more between two times).

The pilot evaluation with two participants was itself an early finding: neither participant understood “reliability” as the visualization defined it, and neither realized the interactive version had a dropdown and hover. We added short explanatory notes for both, explained them verbally, and switched to four pre-configured Google Forms to reduce moderator errors.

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

![Mean Accuracy by Condition](../Visualizations_3/mean_accuracy.png)
**Figure 24.** Assignment 3 mean accuracy by visualization condition.

![Task Accuracy by Condition](../Visualizations_3/task_type_accuracy.png)
**Figure 25.** Assignment 3 accuracy by analytical task and visualization condition.

![Completion Time by Condition](../Visualizations_3/completion_time.png)
**Figure 26.** Assignment 3 task completion time by visualization condition.

![Participant-Level Completion Time](../Visualizations_3/participant_time.png)
**Figure 27.** Assignment 3 completion time for each participant across both conditions.

The results ultimately didn’t support our hypothesis. Participants were less accurate, slower, and slightly less confident with the interactive visualization. The accuracy gap came almost entirely from the quantitative difference task, while the temporal change task was equally difficult in both conditions at 58.3%. Interactive completion times were also much more spread out, with several participants taking more than two minutes longer than they did with the static version.

#### **How the Results Shaped Assignment 4**

We did not take these results as “interaction is worse.” Instead, we determined that interaction that hides the information needed for a comparison makes the comparison harder. The dropdown forced participants to switch views and remember values from one time period while looking at another. The static version performed better because everything a participant needed to compare was visible at once. This principle guided our Assignment 4 decisions:

| Assignment 3 Result | Assignment 4 Design Decision |
|:---|:---|
| Quantitative difference accuracy dropped from 83.3% (static) to 41.7% (interactive) when users had to switch between filtered views | Time is no longer a filter. The temporal line chart shows all five time periods at the same time. |
| Temporal change accuracy was only 58.3% in both conditions | The line chart's connecting lines show change between times directly instead of requiring users to compare separate views. |
| Interactive completion times were longer (159.1 s vs. 112.3 s mean) and more variable (SD 80.7 s vs. 48.9 s) | Linked selection and consistent colors let users follow one location across both charts without searching for it in each one. |
| Lower confidence (5.9 vs. 6.5) and repeated confusion about reliability | Four descriptive quadrant labels and a "How to use this dashboard" guide explain the encoding inside the dashboard. |
| Filtering itself was not the problem; hiding the compared values was | The weekday filter remains, because it narrows the analysis context without hiding times or locations. |

We also kept the study’s limitations in mind. With just twelve participants and only six locations, the results point to a design direction rather than prove that one design is better. The Assignment 4 dashboard has not yet been formally evaluated, so whether these changes improve accuracy and speed remains to be tested.

### Evolution of Findings

#### **How our Understanding Evolved**

- Assignment 1 (assumptions): Before collecting data, our question assumed that availability mainly depended on time of day, and that amenities and outdoor weather might influence where students study.
- Assignment 2 (first patterns): Exploration showed occupancy peaking around 1PM and dropping by 5PM, with the 2nd Floor CS Study Lounge Quiet exceeding 90% occupancy at midday. The Quiet lounge was also the quietest space (about 38–50 dB), while Sandella Cafe and the Lobby Area were the loudest (near 69 dB). Traffic level separated occupancy more clearly (median 55% vs. 40%) than noise (median 56 dB vs. 54 dB). The 1st Floor CS Study Lounge had the highest average availability (over 70%), and the Quiet lounge had the lowest (about 40%). At this stage, we were ranking spaces by their averages.
- Assignment 2 (adding variability): The reliability scatterplot added a second measure: how much availability fluctuates. A location's value to a student now depended on consistency, not just on the average.
- Assignment 3 (how users read it): The evaluation showed that reliability isn’t an intuitive concept for users, and that change across time is hard to read even when all the data is visible.
- Assignment 4 (precise answers): The coordinated dashboard allowed us to answer our questions with specific numbers across locations, times, and weekdays (Findings 1-3).

#### **Patterns That Challenged Our Assumptions**
1. **No location escaped having a midday dip:** In Assignment 2, we saw that occupancy peaked around 1PM overall, and we expected some spaces to act as a fallback during that peak. Instead, all six locations reached their lowest mean availability at 1PM. Even the Quiet lounge, which we thought of as a good backup space, drops to 9.10%. This changed the question from “where is it empty at noon?” to “which location drops the least?” The answer is the 1st Floor CS Study Lounge, which keeps 56.63% availability at 1PM.

2. **Similar averages can hide very different reliability:** Our Assignment 2 bar ranking placed Sandella Cafe and the 4th Floor Study Lounge in the same middle tier. The final dashboard shows nearly identical means (56.16% and 57.53%) but very different standard deviations (29.70 vs 15.86 percentage points). A moderate average had looked like a moderately safe choice, but for Sandella Cafe it is not.

3. **Much of the high variability follows a predictable daily pattern:** Our reliability measure, defined in Assignment 2, treats all variability as unreliability. The line chart showed that the two most variable locations, the Quiet lounge and Sandella Cafe, follow a regular daily cycle: high availability at 9AM, a steep drop at 1PM, and a recovery above their morning levels by 5PM (73.31% and 85.93%). Because standard deviation is calculated across all times, a large share of their variability likely comes from time of day rather than from unpredictable day-to-day changes. For a student who knows what time it is, these spaces may be more predictable than the scatterplot alone suggests. This is a limitation of how we defined reliability. A future version could measure variability within each time slot across days.

4. **Whether “quiet” means “hard to find a seat” depends on the time:** Assignment 2 suggested that the quietest space was also the hardest place to find a seat. The temporal view shows that this is true at midday (9.10% at 1PM), but not in the morning or late afternoon, when the Quiet lounge’s availability is above 70%.

5. **The best location is stable across weekdays, but the worst is not:** The 1st Floor CS Study Lounge had the highest availability on every weekday. The lowest-availability location changed from the Quiet lounge (Monday through Thursday) to the Lobby Area (Friday), suggesting that low availability depends more on the day than high availability does.

#### **Summary**

Over the semester, our project moved from describing study spaces to supporting a decision: where should a student go, and at what time? Each stage reduced granularity and increased comparability. We recorded fewer attributes, normalized seat counts into rates, and replaced spatial sketches with charts built on common scales. The Assignment 3 evaluation then shaped how the final views should be combined. Our understanding of the CDRLC changed in the same way. Averages first suggested a simple ranking of spaces, adding variability showed that averages can be misleading, and the temporal view showed that some of that variability is a predictable daily rhythm rather than unpredictability.

# Task 4: Development Process and Individual Contributions

## Technical Challenges

### Challenge 1: Selecting Locations in the Temporal Line Chart

**Problem:** Selecting a study location in the temporal line chart was less intuitive than in the scatterplot. Users must click directly on one of a location's five markers, and clicking anywhere else along the connecting line does not select that location. Many users would naturally expect to click anywhere on a line.

**Why It Was Challenging:** The dashboard uses linked selection, so a location selected in one visualization should also be highlighted in the other. However, the temporal chart is made up of separate markers joined by lines, and Plotly's selection works on individual data points. The line segments between markers are not data points, so they cannot be selected. Making selection easier without selecting nearby points by accident was difficult.

**Approaches and Resolution:** I experimented with adjusting the chart's interaction settings to make the markers easier to hit. The chart already used `hovermode="closest"` with `hoverdistance=30`, which sets how many pixels away the pointer can be from a marker and still register it. The markers were drawn at size 8, which controls how large they appear. I also tried adding a `clickDistance` setting to the chart configuration, but it had no observable effect. None of these settings made the connecting line selectable, because the settings act on the five markers per location and the line has nothing to select. A more forgiving setup also made it more likely that markers from different locations would be selected by accident when they were close together. I ultimately retained point-based selection instead of adding a less accurate interaction, and I added instructions to the dashboard explaining that users should click a marker rather than the connecting line.

**Remaining Limitation:** Users must still click directly on one of the five markers to trigger linked selection. The dashboard instructions help explain this, but the behavior is still a limitation of the current implementation.

**What I Learned:** Making an interactive chart easier to use involves balancing ease of selection against accuracy. Increasing interaction sensitivity does not necessarily improve the user experience if it also increases unintended selections.

**Supporting Evidence:**

The temporal chart uses markers for the five time periods and connecting lines to show how availability changes through the day. Selection interaction is based on the markers, so users must click directly on a marker to select a location.

![Challenge 1 Pic 1](../Visualizations_4/challenge_1_pic_1.png)

**Figure 28.** Temporal Availability Line Chart, where selection works on the markers but not on the connecting lines.

These are the interaction settings I tried in the temporal chart. None of them made the line itself selectable.

```python
# pointer distance for registering a marker
fig2.update_layout(hovermode="closest", hoverdistance=30)
# displayed marker size
fig2.update_traces(marker=dict(size=8))
# click-distance setting (no observable effect)
st.plotly_chart(fig2, ..., config={"clickDistance": 10})
```

![Challenge 1 Pic 2](../Visualizations_4/challenge_1_pic_2.png)

**Figure 29.** Testing the hover and click-distance settings on the temporal line chart.

![Challenge 1 Pic 3](../Visualizations_4/challenge_1_pic_3.png)

**Figure 30.** Result of the interaction settings, which still did not allow selection along the connecting line.

Because the limitation remained, I added instructions to the dashboard's "How to use this dashboard" section. They do not remove the limitation, but they tell users to select one of the five markers rather than the line.

![Challenge 1 Pic 4](../Visualizations_4/challenge_1_pic_4.png)

**Figure 31.** Dashboard instructions explaining that a location is selected by clicking a marker in the temporal chart.

### Challenge 2: Maintaining Consistent Colors Across Visualizations

**Problem:** The same study location could appear in different colors in the scatterplot and temporal line chart. For example, the 2nd Floor CS Study Lounge Quiet was one color in the scatterplot and a different color in the line chart. The locations also appeared in a different order in each chart's legend. This made it harder to find and follow the same location across the two views.

**Why It Was Challenging:** The dashboard uses two separate Plotly charts, and relying on their default color assignments and category ordering did not guarantee that they would match. Both charts show the same six study locations, so any mismatch in color or legend order made comparisons and linked selection harder to follow.

**Approaches and Resolution:** I created an explicit color mapping that assigns one color to each study location and applied it to both charts with Plotly's `color_discrete_map` parameter. I also defined a shared `location_order` and applied it to both charts with the `category_orders` parameter. Each location now keeps the same color and legend position in both visualizations.

**Remaining Limitation:** The colors and order are hard-coded for the current six locations. Adding or renaming a location requires editing the shared dictionary, and the name must match the data exactly. A name that does not match is not flagged. Plotly assigns it a default color instead, so the consistency would break without any error. For example, the dataset uses "4th Floor Study lounge" with a lowercase "l", and the mapping uses the same spelling. Each chart also still has its own legend, so users see the same six entries twice.

**What I Learned:** Visual consistency across multiple charts should be explicitly controlled rather than relying on default chart behavior. Shared color mappings and category ordering make it easier to recognize the same categories in different views and reduce confusion when comparing them.

**Supporting Evidence:**

The original Study Space Reliability Scatterplot shows the initial color assignments and legend ordering before any mapping was applied. The 1st Floor Sandella Cafe is selected to make its assigned color easy to see.

![Challenge 2 Scatterplot](../Visualizations_4/challenge_scatterplot_color.png)

**Figure 32.** Original Study Space Reliability Scatterplot with the 1st Floor Sandella Cafe selected, before consistent colors were applied.

The original Temporal Availability Line Chart shows the same selected study location. Comparing the two screenshots reveals that the location appeared in a different color and legend position across the visualizations, making it harder to follow the same location between charts.

![Challenge 2 Temporal Line Chart](../Visualizations_4/challenge_line_chart_color.png)

**Figure 33.** Original Temporal Availability Line Chart with the same location selected, showing a different color and legend position.

To fix both problems, I defined a shared `location_colors` dictionary and a `location_order` list, then applied them to both charts.

```python
fig  = px.scatter(..., color="location", category_orders={"location": location_order},
                  color_discrete_map=location_colors)
fig2 = px.line(...,    color="location", category_orders={"location": location_order, "time": time_order},
                  color_discrete_map=location_colors)
```

![Challenge 2 Pic 1](../Visualizations_4/challenge_2_pic_1.png)

**Figure 34.** Dashboard after applying the shared color mapping and legend order (view 1 of 3).

![Challenge 2 Pic 2](../Visualizations_4/challenge_2_pic_2.png)

**Figure 35.** Dashboard after applying the shared color mapping and legend order (view 2 of 3).

![Challenge 2 Pic 3](../Visualizations_4/challenge_2_pic_3.png)

**Figure 36.** Dashboard after applying the shared color mapping and legend order (view 3 of 3).

## Team Contributions

Both team members contributed to every assignment. The tables below show who led each part of the work. Contributions are also visible in the repository's commit history: [all commits](https://github.com/microwaves22/Ye-Ng-CS424/commits/main), [Assignment 4 commits](https://github.com/microwaves22/Ye-Ng-CS424/commits/main/Assignment_4), and [dataset commits](https://github.com/microwaves22/Ye-Ng-CS424/commits/main/Data).

#### Assignment 1: Observation and Data Collection Plan

| Type of Work | Both | Michelle | Elizabeth | Evidence |
|:---|:---|:---|:---|:---|
| **Implementation** (data collection and dataset) | Planned and ran the pilot test and took notes; split data collection roughly 50/50 using a [shared Google Calendar](https://calendar.google.com/calendar/u/0?cid=YjE2YTU3M2UyNDFhZTBmNTMzMTZkODcwYTdhYjYzZDBlMDYwMmFlOTk1NTNkOTZmNWZkMWNkNzM3MWQ1NGFjZEBncm91cC5jYWxlbmRhci5nb29nbGUuY29t); both entered observations in the spreadsheet | Walked to each location to count chairs and outlets and record seating types; created the collection calendar; wrote the pilot protocol and timing; created the pilot dataset and the final dataset; added photos of the study areas | Prepared the cleaned data files and added the dataset links to the report | `Data/`, `Visualizations_1/` |
| **Analysis** (design and abstraction) | Met with the professor to review the topic and attributes; revised the post-pilot data dictionary and created the final data dictionary | Created three visualization sketches and a refined sketch; wrote each sketch's marks, channels, attributes and the domain question it answers | Created the initial data dictionary; wrote the four task abstractions; created three visualization sketches and a refined sketch | `Visualizations_1/` |
| **Documentation** | Brainstormed the project idea; wrote the topic description, domain questions and attributes | Wrote the initial observation description and domain questions; pilot findings and issues (Task 2); data description, limitations and biases, abstraction reflection and refined domain questions (Task 3); sketch summaries (Task 5); collaboration process (Task 7) | Revised the observation description and domain questions, the pilot findings and the first half of Task 3; wrote the design summary (Task 6); embedded the sketches; formatting and clean-up | `Assignment_1.md` |

#### Assignment 2: Exploration and Visualization Alternatives

| Type of Work | Michelle | Elizabeth | Evidence |
|:---|:---|:---|:---|
| **Implementation** | Heatmap of occupancy by weekday and time (Visualization 1); noise vs. seat availability code, the traffic-level confounder and the seat availability chart in the exploration notebook | Merged the weather and study data, derived the new attributes, fixed the data-entry typos and saved `transformed_study_data.csv`; first exploratory chart and file naming convention; scatterplot (Visualization 2) and ranked bar charts (Visualization 3); hover, quadrant and consistent-color iterations for Visualizations 2 and 3; added the newly collected data | `Notebooks/Task_2_Data_Prep.ipynb`, `Notebooks/Task_3_Data_Exploration.ipynb`, `Notebooks/Vis_1.ipynb` to `Vis_3.ipynb`, `Data/transformed_study_data.csv` |
| **Analysis** | Explained what the exploratory visualizations show; corrected the traffic-level interpretation; proposed interactions for Visualization 1 | Wrote the four revised domain questions; described the exploratory visualizations and revised the descriptions of the plots; explained the rationale and interactions for Visualizations 2 and 3 | `Notebooks/` |
| **Documentation** | Embedded the figures next to their descriptions and revised Task 3; Visualization 1 write-up; current design summary (Task 7) | Task 1 questions; Task 2 data preparation and the reasoning behind the transformations; Visualization 2 and 3 write-ups; Task 6 iterations; file links and path fixes | `Assignment_2.md`, `Visualizations_2/` |

#### Assignment 3: Interaction and Evaluation

| Type of Work | Michelle | Elizabeth | Evidence |
|:---|:---|:---|:---|
| **Implementation** | Set up the four Google Forms, participant IDs and meeting times; organized the counterbalancing groups; wrote the study scripts and participant message; collected data from all participants | Built the static and interactive visualizations in Plotly (time dropdown, hover details, point sizing, package information); cleaned and prepared the evaluation data | `Notebooks/Assignment_3.ipynb`, `Data/evaluation_results_cleaned.csv` |
| **Analysis** | Created the counterbalancing plan; ran the pilot evaluation and the adjustments it required; created the study questions | Reviewed the study questions; wrote the evaluation question, hypothesis, task sets and expected answers; defined variables and measurements; analyzed accuracy, completion time and task-level results; wrote the evaluation discussion and reflection | `Notebooks/Quantitative_Vis_Analysis.ipynb`, `Visualizations_3/` |
| **Documentation** | Evaluation plan and script (Task 2); evaluation write-up (Task 3) | Visualization write-up (Task 1); evaluation design write-up (Task 2) and the revised script; pilot evaluation summary; quantitative analysis (Task 4); reflection and recommendations (Task 5) | `Assignment_3.md` |

#### Assignment 4: Visual Analytics Interface

| Type of Work | Michelle | Elizabeth | Evidence |
|:---|:---|:---|:---|
| **Implementation** | Extra credit and its clustering code | Coded the final Streamlit dashboard: reliability scatterplot, temporal line chart, linked selection, weekday filter and shared color mapping; wrote the setup and run instructions | `Assignment_4/app.py`, `Assignment_4/README.md`. Elizabeth: [`ba5d4ba`](https://github.com/microwaves22/Ye-Ng-CS424/commit/ba5d4ba) (initial Streamlit set-up), [`7a9b53c`](https://github.com/microwaves22/Ye-Ng-CS424/commit/7a9b53c) (visualizations and interactions), [`b5ed041`](https://github.com/microwaves22/Ye-Ng-CS424/commit/b5ed041) (visualization clean-up), [`1ba1d41`](https://github.com/microwaves22/Ye-Ng-CS424/commit/1ba1d41) (updated instructions). Michelle: [`<clustering commit>`](https://github.com/microwaves22/Ye-Ng-CS424/commit/<hash>) |
| **Analysis** | Ran and evaluated the K-Means clustering analysis across different cluster counts and availability/variability features to group the six study locations and compare cluster assignments | Investigated the data and wrote three findings with the supporting analysis and evidence | `Visualizations_4/`. Elizabeth: [`1f14cb0`](https://github.com/microwaves22/Ye-Ng-CS424/commit/1f14cb0) (Finding 1), [`f75ce82`](https://github.com/microwaves22/Ye-Ng-CS424/commit/f75ce82) (Finding 2), [`f2603b4`](https://github.com/microwaves22/Ye-Ng-CS424/commit/f2603b4) (Finding 3), [`08edcd5`](https://github.com/microwaves22/Ye-Ng-CS424/commit/08edcd5) (questions the data could not resolve). Michelle: [`<clustering commit>`](https://github.com/microwaves22/Ye-Ng-CS424/commit/<hash>) |
| **Documentation** | Evolution of the project (Task 3); first draft of the contributions (Task 4) | Interface description (Task 1); findings (Task 2); technical challenges and evidence (Task 4); revised contributions | `Assignment_4.md`, `Assignment_4/README.md`. Michelle: [`7a73585`](https://github.com/microwaves22/Ye-Ng-CS424/commit/7a73585) (timeline overview), [`26ae2f9`](https://github.com/microwaves22/Ye-Ng-CS424/commit/26ae2f9) (domain question evolution), [`3544f5b`](https://github.com/microwaves22/Ye-Ng-CS424/commit/3544f5b) (evolution of evaluation and design), [`cc3e731`](https://github.com/microwaves22/Ye-Ng-CS424/commit/cc3e731) (Task 3 finishing touches and contributions), [`e299352`](https://github.com/microwaves22/Ye-Ng-CS424/commit/e299352) (contribution notes). Elizabeth: [`4dd54d4`](https://github.com/microwaves22/Ye-Ng-CS424/commit/4dd54d4) (Task 1 report), [`615816f`](https://github.com/microwaves22/Ye-Ng-CS424/commit/615816f) (Task 1 screenshots), [`68d0b19`](https://github.com/microwaves22/Ye-Ng-CS424/commit/68d0b19) (Task 4 notes), [`bceb920`](https://github.com/microwaves22/Ye-Ng-CS424/commit/bceb920) (technical challenges), [`876dfde`](https://github.com/microwaves22/Ye-Ng-CS424/commit/876dfde) (revised group contributions) |

# Extra Credit: Automated Reliability Clustering & Parameter Control

## Analytical Motivation & Domain Questions

In the reliability scatterplot, locations are split into four quadrants using fixed reference lines at the mean availability across the six spots (53.64%) and the mean standard deviation (20.47 percentage points). Those cutoffs are straightforward to read, but they force hard boundaries between spots that are fairly close. For example, the 2nd Floor Collaborative (52.91%) and the 4th Floor Study lounge (57.53%) are only 4.6 points apart, yet land in different availability quadrants.

K-Means clustering groups the six locations by similarity instead of arbitrary cutoffs, updating automatically when the weekday filter changes. We added it to explore four questions:

1. **Similar behavior:** Do locations with similar average availability also have similar day-to-day spread?
2. **Swinging vs. steady spots:** Do locations with a sharp morning-to-midday drop separate cleanly from steadier ones?
3. **Comparison with quadrants:** Where clustering disagrees with the manual quadrants, which locations sit near a boundary?
4. **Stability:** How much do the groups shift when we change `k`, the features, or the weekday filter?

## Interactive Parameter Control

The clustering view sits below the main charts and responds to the same weekday filter, along with three sidebar controls:

| Control | Options | What It Does |
|:---|:---|:---|
| **Number of clusters (k)** | Slider: 2 to 4 (default: 3) | Sets how many groups K-Means forms |
| **Cluster locations on** | *Mean availability + Std dev* or *Mean availability + Midday drop (9 AM minus 1 PM)* | Switches between overall spread and the morning-to-midday drop |
| **Standardize features** | On (default) / Off | Scales features to mean 0 and SD 1 so scale differences don't skew distance |

When you adjust these controls, the dashboard updates:

- **Cluster scatterplot:** Plots the six locations colored by cluster with black `X` markers for cluster centroids. Clusters are ordered from highest to lowest mean availability (`Cluster 1` first).
- **Silhouette scores:** Shows the score for the current `k` alongside `k = 2, 3, 4` for comparison.
- **Tables:** A cluster summary table (members, average availability, average SD, average midday drop) and a membership table comparing each location's cluster to its manual quadrant.
- **Linked highlight:** Draws a ring around whichever location is currently selected in the top two charts.

Clustering runs with `n_init=10` and `random_state=42` on the filtered data. Midday drop is calculated as mean availability at 9 AM minus mean availability at 1 PM.

![Extra Credit Clustering k=3](../Visualizations_4/extra_credit_k3.png)

*Figure E1. K-Means clusters at k = 3 using mean availability and standard deviation across all weekdays (`X` marks centroids).*

![Extra Credit Clustering k=2](../Visualizations_4/extra_credit_k2.png)

*Figure E2. K-Means clusters at k = 2 on the same features, splitting into a high-variability pair and a four-location group.*

![Extra Credit Controls and Summary Table](../Visualizations_4/extra_credit_controls.png)

*Figure E3. Sidebar clustering controls alongside the cluster summary and membership tables.*

## Analytical Example: k = 2 vs. k = 3

With all weekdays selected and features standardized (`n_init=10`, `random_state=42`), the six locations group as follows:

| Location | Mean availability (%) | Std dev (pp) | Manual quadrant | k = 2 | k = 3 |
|:---|---:|---:|:---|:---|:---|
| 1st Floor CS Study Lounge | 71.84 | 14.02 | High availability, low variability | Stable group | Cluster 1 (most available) |
| 4th Floor Study lounge | 57.53 | 15.86 | High availability, low variability | Stable group | Cluster 2 |
| 2nd Floor CS Study Lounge Collaborative | 52.91 | 16.33 | Low availability, low variability | Stable group | Cluster 2 |
| 1st Floor Lobby Area | 43.01 | 15.18 | Low availability, low variability | Stable group | Cluster 2 |
| 1st Floor Sandella Cafe | 56.16 | 29.70 | High availability, high variability | High-variability group | Cluster 3 |
| 2nd Floor CS Study Lounge Quiet | 40.41 | 31.73 | Low availability, high variability | High-variability group | Cluster 3 |

**Cluster centers**

| Setting | Cluster | Locations | Avg. mean availability (%) | Avg. std dev (pp) |
|:---|:---|:---|---:|---:|
| k = 2 | Stable group | CS Lounge, Lobby, Collaborative, 4th Floor | 56.32 | 15.35 |
| k = 2 | High-variability group | Sandella Cafe, Quiet | 48.28 | 30.71 |
| k = 3 | Cluster 1 | CS Lounge | 71.84 | 14.02 |
| k = 3 | Cluster 2 | Lobby, Collaborative, 4th Floor | 51.15 | 15.79 |
| k = 3 | Cluster 3 | Sandella Cafe, Quiet | 48.28 | 30.71 |

**Moving from k = 2 to k = 3.** Sandella Cafe and the Quiet lounge stay paired together in both settings. Raising `k` to 3 splits off the 1st Floor CS Study Lounge (71.84% mean availability, roughly 20 points above the other three lower-spread spots), which aligns with it staying highest across weekdays in the line chart. At `k = 4`, CS Lounge, Sandella Cafe, and Quiet lounge each become singletons, leaving only Lobby, Collaborative, and 4th Floor grouped together.

**Where clustering and manual quadrants differ.** The manual quadrants split Sandella Cafe (`High/High`) and 2nd Floor Quiet (`Low/High`) because their means sit on opposite sides of 53.64%. K-Means groups them together because both have much higher standard deviations (29.70 and 31.73) than the other four spots (14.02 to 16.33), driven by strong morning/evening availability (Sandella: 80.01% at 9 AM, 85.93% at 5 PM; Quiet: 70.53% at 9 AM, 73.31% at 5 PM) followed by a sharp drop at 1 PM (26.19% and 9.10%).

**Choosing k.** Silhouette score peaks at `k = 2` (0.40) and drops at `k = 3` (0.34) and `k = 4` (0.24). Statistically `k = 2` is cleaner, while `k = 3` is more useful if you want to isolate the single highest-availability, low-spread space, which is why `k` is left adjustable.

**Switching to midday drop.** Using midday drop (`9 AM - 1 PM`) instead of standard deviation at `k = 3` (standardized, silhouette 0.33) produces the same three groups. Sandella Cafe (53.82 pp) and Quiet lounge (61.43 pp) drop far more than the other four locations (23.48 to 30.44 pp), pointing to the midday dip as a main driver of their variability.

## Limitations

- **Small sample (n = 6).** With only six locations, shifting one space or changing `k` can noticeably alter clusters and silhouette scores, so treat this as exploratory rather than definitive.
- **Feature scaling sensitivity.** Mean availability (40.41%–71.84%) and standard deviation (14.02–31.73 pp) have different spreads. Turning standardization off at `k = 2` shifts the split to `{CS Lounge, Collaborative, 4th Floor}` vs. `{Lobby, Sandella Cafe, Quiet}` and lowers silhouette from 0.40 to 0.23, making mean availability weigh more heavily.
- **Choice of k.** There is no single right `k`; silhouette favors `k = 2`, while `k = 4` creates three single-location clusters that don't reflect shared group behavior.
- **Small weekday subsamples.** Filtering to a single weekday leaves 3 dates per location (15 total dates across three weeks). At `k = 3`, Monday and Thursday match the overall grouping, while Tuesday isolates Quiet and CS Lounge, Wednesday gives `{CS Lounge, 4th Floor}`, `{Lobby, Collaborative}`, and `{Sandella Cafe, Quiet}`, and Friday isolates Lobby and Quiet. Silhouette also swings from 0.25 (Friday) to 0.50 (Wednesday), so single-day clusters only describe those three observation dates.
- **Two dimensions only.** Clustering on summary metrics misses *when* peaks or dips happen beyond the chosen pair; use the temporal chart alongside it to see full-day patterns.
- **Snapshot in time.** Data covers September 21 to October 9, 2026, so patterns may not hold later in the term.