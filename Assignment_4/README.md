# CDRLC Study Space Analysis Dashboard

## Overview

This project is an interactive Streamlit dashboard that explores seat availability and consistency across six study locations in UIC's CDRLC building. This README contains the setup instructions.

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