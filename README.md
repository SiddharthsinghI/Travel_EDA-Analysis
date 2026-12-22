# Travel Agency – Data Cleaning & Exploratory Data Analysis

## Project Overview

This project focuses on analysing travel tour departure delays using Python. The objective is to identify patterns, explore potential factors contributing to delays, and present findings through statistical analysis and visualisations.

The project includes data cleaning, exploratory data analysis (EDA), root-cause hypothesis development, statistical hypothesis testing and visual summaries.

**Dataset:** Synthetic Travel Agency Dataset  
**Total Cleaned Records:** 12,000  
**Total Columns:** 27

## Project Objectives

- Clean and validate the raw travel agency dataset.
- Identify missing values and duplicate records.
- Analyse departure delays across different time periods.
- Investigate potential factors associated with tour delays.
- Perform statistical hypothesis testing.
- Develop preliminary root-cause hypotheses.
- Present important findings through charts and visual summaries.

## Project Structure

```text
Travel-Agency-EDA/
│
├── data/
│   ├── travel_tours_raw_synthetic.csv
│   └── travel_tours_cleaned.csv
│
├── output/
│   ├── delay_distribution.png
│   ├── monthly_delay.png
│   ├── weekday_delay.png
│   ├── hourly_delay.png
│   ├── seasonal_delay.png
│   ├── weather_delay.png
│   ├── transport_delay.png
│   ├── group_size_delay.png
│   ├── guide_experience_delay.png
│   └── destination_delay.png
│
├── root_cause_hypothesis.md
├── visual_summary.md
├── clean_data.py
├── eda_analysis.py
└── README.md
```

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy
- Visual Studio Code

## Data Cleaning

The raw dataset was processed using Pandas.

The following operations were performed:

1. Loaded and inspected the raw dataset.
2. Identified missing values and duplicate booking IDs.
3. Removed 60 duplicate booking records.
4. Handled missing group sizes using median imputation.
5. Handled missing guide experience using median imputation.
6. Replaced missing weather conditions with Unknown.
7. Standardised destination names.
8. Converted date columns into datetime format.
9. Performed numerical and timestamp validation.
10. Exported the cleaned dataset.

### Data Cleaning Results

| Metric | Result |
|---|---:|
| Original records | 12,060 |
| Cleaned records | 12,000 |
| Duplicate records removed | 60 |
| Columns | 27 |

## Exploratory Data Analysis

EDA was performed to understand departure delay patterns across multiple dimensions.

### 1. Overall Delay Analysis

- Average delay: 40.17 minutes
- Median delay: 30 minutes
- Maximum delay: 240 minutes
- Minimum delay: -15 minutes
- Delayed tours: 8,538
- Delay percentage: 71.15%

### 2. Time-Based Analysis

The following analyses were performed:

- Monthly average departure delays.
- Day-of-week departure delays.
- Departure-hour analysis.
- Seasonal departure delays.

### 3. Factor-Based Analysis

The dataset was also analysed based on:

- Weather conditions.
- Transport modes.
- Group sizes.
- Guide experience.
- Travel destinations.

## Statistical Hypothesis Testing

A Welch independent samples t-test was performed to compare departure delays under rainy and clear weather conditions.

| Metric | Result |
|---|---:|
| Clear weather average | 36.18 minutes |
| Rainy weather average | 47.71 minutes |
| Mean difference | 11.53 minutes |
| T-statistic | 15.6826 |
| P-value | 1.33 × 10⁻⁵⁴ |
| 95% Confidence Interval | 10.09–12.98 minutes |

The test indicated a statistically significant difference between the two weather groups in the analysed dataset.

## Root-Cause Hypothesis

Potential factors associated with departure delays were identified:

- Weather conditions may affect transportation and road conditions.
- Monsoon travel conditions may contribute to higher delays.
- Transport scheduling and coordination may influence departure times.
- Larger tour groups may require additional boarding and coordination time.
- Guide experience may influence group management.
- Destination-specific accessibility and transportation conditions may influence delays.
- Departure timing and weekend travel activity may be associated with delays.

These are preliminary hypotheses and require validation using actual operational records.

## Visual Summary

Visualisations were generated to communicate the major findings.

The charts include:

1. Overall delay distribution.
2. Monthly average departure delays.
3. Day-of-week delay comparison.
4. Departure-hour delay trends.
5. Seasonal delay comparison.
6. Weather-condition comparison.
7. Transport-mode comparison.
8. Group-size comparison.
9. Guide-experience comparison.
10. Destination-wise comparison.

The visual summary highlights important patterns and makes the analytical findings easier to understand.

## How to Run the Project

### Step 1: Install required libraries

```bash
pip install pandas numpy matplotlib seaborn scipy
```

### Step 2: Run the data cleaning script

```bash
python clean_data.py
```

This generates the cleaned dataset inside the output folder.

### Step 3: Run the EDA script

```bash
python eda_analysis.py
```

This performs the exploratory analysis, statistical testing and generates visualisations.

## Final Deliverables

- Raw and cleaned datasets.
- Python data-cleaning script.
- Python EDA analysis script.
- Generated EDA charts.
- Root-cause hypothesis document.
- Visual summary document.
- Statistical hypothesis testing results.
- Project README documentation.

## Limitations

The dataset used in this project is synthetic and contains simulated travel-tour records. Therefore, the findings demonstrate data analytics techniques and potential relationships rather than verified travel agency operational patterns.

Actual agency booking records, transportation logs and weather information are required to validate the findings and establish real operational root causes.

## Conclusion

The project demonstrates a complete introductory data analytics workflow, starting from raw data cleaning and validation through exploratory analysis, statistical testing, root-cause hypothesis development and visual reporting.

The findings provide a structured starting point for investigating travel departure delays using real operational data.
