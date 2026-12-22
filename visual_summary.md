# Visual Summary – Travel Agency Delay Analysis

## 1. Overview

This visual summary presents the key findings from the exploratory data analysis of 12,000 travel-tour records. The analysis focuses on departure delays, seasonal trends, weather conditions, transportation modes and destination-wise differences.

**Note:** The dataset is synthetic and the findings are illustrative, not actual agency performance results.

## 2. Overall Delay Distribution

**Chart:** delay_distribution.png

- Total tours: 12,000
- Average delay: 40.17 minutes
- Median delay: 30 minutes
- Tours delayed by more than 15 minutes: 71.15%

**Observation:** A substantial proportion of tours experience delays exceeding the 15-minute threshold in this dataset.

## 3. Monthly Delay Trends

**Chart:** monthly_delay.png

- Highest average delay: June – 54.34 minutes
- Lowest average delay: January – 32.48 minutes

**Observation:** June to September show consistently higher average delays.

## 4. Seasonal Comparison

**Chart:** seasonal_delay.png

- Monsoon: 52.26 minutes
- Festive: 35.62 minutes
- Summer: 34.27 minutes
- Winter: 32.86 minutes

**Observation:** Monsoon has the highest average departure delay.

## 5. Weather Condition Comparison

**Chart:** weather_delay.png

- Heavy Rain: 52.44 minutes
- Rain: 46.51 minutes
- Clear: 36.18 minutes

**Observation:** Rainy conditions are associated with higher average departure delays.

## 6. Transport Mode Comparison

**Chart:** transport_delay.png

- Flight: 45.12 minutes
- Bus: 39.32 minutes
- Train: 38.72 minutes
- Private Coach: 36.84 minutes

**Observation:** Flights have the highest average departure delay among the analysed transport modes.

## 7. Destination-wise Comparison

**Chart:** destination_delay.png

- Highest: Darjeeling – 42.04 minutes
- Lowest: Udaipur – 37.01 minutes

**Observation:** Average delays vary across destinations, although the differences are relatively small.

## 8. Statistical Evidence

A Welch independent samples t-test compared rainy and clear weather tours.

- Mean difference: 11.53 minutes
- P-value: 1.33 × 10⁻⁵⁴
- 95% confidence interval: 10.09–12.98 minutes

**Observation:** A statistically significant difference was observed between rainy and clear weather groups in this synthetic dataset.

## 9. Overall Conclusion

The analysis identifies seasonal and weather-related patterns as important areas for further investigation. Transport mode and destination also show differences in average delays.

These findings can guide future investigation using actual travel agency booking, transport and incident records.