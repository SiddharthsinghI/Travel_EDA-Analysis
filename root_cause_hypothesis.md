# Root Cause Hypothesis Analysis
## Travel Agency – Stage 1: Data Cleaning and EDA

### 1. Objective

The objective of this analysis is to identify potential factors contributing to departure delays in group tours. Exploratory Data Analysis (EDA) was performed across weather conditions, seasons, transport modes, group sizes, guide experience, destinations, departure hours and days of the week.

### 2. Key Findings and Root Cause Hypotheses

| Factor | Observed Finding | Possible Root Cause Hypothesis |
|---|---|---|
| Weather | Rainy tours averaged 47.71 minutes of delay, compared with 36.18 minutes for clear weather. | Rainfall may affect road conditions, traffic and transportation schedules. |
| Season | Monsoon recorded the highest average delay of 52.26 minutes. | Seasonal weather conditions may contribute to transportation disruptions. |
| Transport Mode | Flights recorded the highest average delay at 45.12 minutes. | Airline scheduling, airport procedures and coordination may contribute to delays. |
| Group Size | Groups of 31–50 people averaged 42.10 minutes of delay. | Larger groups may require additional boarding and coordination time. |
| Guide Experience | Guides with 0–2 years of experience recorded 41.36 minutes of average delay. | Less-experienced guides may need additional time for group coordination. |
| Destination | Darjeeling recorded the highest average delay at 42.04 minutes. | Local road conditions, accessibility and destination-specific logistics may influence delays. |
| Departure Hour | 6 PM departures recorded the highest average delay at 42.71 minutes. | Evening traffic and scheduling constraints may contribute to delays. |
| Day of Week | Saturday recorded the highest average delay at 41.35 minutes. | Higher weekend travel activity may influence transportation and coordination. |

### 3. Statistical Evidence

A Welch independent samples t-test was conducted to compare rainy-weather and clear-weather departure delays.

- Clear weather average delay: 36.18 minutes
- Rainy weather average delay: 47.71 minutes
- Mean difference: 11.53 minutes
- T-statistic: 15.6826
- P-value: 1.33 × 10⁻⁵⁴
- 95% Confidence Interval: 10.09 to 12.98 minutes

The result indicates a statistically significant difference between the two weather groups in the analysed dataset.

### 4. Investigation Priorities

1. Investigate weather-related transportation disruptions.
2. Examine monsoon-period travel and road conditions.
3. Review flight scheduling and airport coordination.
4. Evaluate boarding and coordination procedures for larger groups.
5. Review destination-specific transport arrangements.

### 5. Limitations

The dataset used for this analysis is synthetic and contains simulated travel-tour records. Therefore, the findings demonstrate analytical methods and potential relationships rather than verified operational causes.

Actual agency booking records, transport incident logs, weather records and tour-operation reports are required to validate these hypotheses.

### 6. Conclusion

Weather conditions and seasonal patterns show the strongest differences in average departure delays among the analysed variables. Transport mode, group size, guide experience, destination and departure timing also show differences that may warrant further investigation.

These findings provide an initial set of hypotheses for future investigation using actual travel agency operational data.