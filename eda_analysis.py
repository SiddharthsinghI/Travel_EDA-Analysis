import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Load cleaned dataset
df = pd.read_csv(
    "output/travel_tours_cleaned.csv"
)

# Convert date columns into datetime format
date_columns = [
    "departure_date",
    "planned_departure",
    "actual_departure"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col])

print("Cleaned dataset loaded successfully!")

print("Dataset shape:", df.shape)

print(df.head())

# Dataset information
print("\nDATASET INFORMATION")
df.info()

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum().sum())

# Check duplicate records
print("\nDUPLICATES")
print(df.duplicated(subset="booking_id").sum())

# Overall delay analysis

print("\nOVERALL DELAY ANALYSIS")

print(
    df["departure_delay_min"].describe()
)

average_delay = df["departure_delay_min"].mean()

median_delay = df["departure_delay_min"].median()

maximum_delay = df["departure_delay_min"].max()

minimum_delay = df["departure_delay_min"].min()

print("\nAverage Delay:", round(average_delay, 2), "minutes")

print("Median Delay:", round(median_delay, 2), "minutes")

print("Maximum Delay:", maximum_delay, "minutes")

print("Minimum Delay:", minimum_delay, "minutes")

# Identify delayed tours

delayed_tours = df[
    df["departure_delay_min"] > 15
]

total_tours = len(df)

total_delayed = len(delayed_tours)

delay_percentage = (
    total_delayed / total_tours
) * 100

print("\nDELAY ANALYSIS")

print("Total Tours:", total_tours)

print("Delayed Tours:", total_delayed)

print(
    "Delay Percentage:",
    round(delay_percentage, 2), "%"
)

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="departure_delay_min",
    bins=40,
    kde=True
)

plt.axvline(
    15,
    color="red",
    linestyle="--",
    label="15-minute delay threshold"
)

plt.axvline(
    df["departure_delay_min"].mean(),
    color="green",
    linestyle="--",
    label="Average delay"
)

plt.title(
    "Distribution of Travel Departure Delays",
    fontsize=15
)

plt.xlabel("Departure Delay (Minutes)")
plt.ylabel("Number of Tours")

plt.legend()
plt.tight_layout()

plt.savefig(
    "output/delay_distribution.png",
    dpi=300
)

plt.show()

# STEP 6: MONTHLY DELAY ANALYSIS

# Extract month information
df["month_num"] = df["departure_date"].dt.month
df["month_name"] = df["departure_date"].dt.month_name()

# Calculate average delay for each month
monthly_delay = (
    df.groupby(["month_num", "month_name"])["departure_delay_min"]
    .mean()
    .reset_index()
    .sort_values("month_num")
)

print("\nMONTHLY AVERAGE DEPARTURE DELAYS:")
print(monthly_delay)

# Create bar chart
plt.figure(figsize=(12, 6))

sns.barplot(
    data=monthly_delay,
    x="month_name",
    y="departure_delay_min"
)

plt.title("Average Departure Delay by Month", fontsize=15)
plt.xlabel("Month")
plt.ylabel("Average Delay (Minutes)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("output/monthly_delay.png", dpi=300)
plt.show()

# STEP 7: DAY-OF-WEEK DELAY ANALYSIS

weekday_order = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
]

# Calculate average delay by weekday
weekday_delay = (
    df.groupby("day_of_week")["departure_delay_min"]
    .mean()
    .reindex(weekday_order)
    .reset_index()
)

print("\nAVERAGE DEPARTURE DELAY BY DAY:")
print(weekday_delay)

# Create bar chart
plt.figure(figsize=(10, 6))

sns.barplot(
    data=weekday_delay,
    x="day_of_week",
    y="departure_delay_min"
)

plt.title("Average Departure Delay by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Average Delay (Minutes)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/weekday_delay.png", dpi=300)
plt.show()

# STEP 8: DEPARTURE HOUR ANALYSIS

# Extract planned departure hour
df["departure_hour"] = df["planned_departure"].dt.hour

# Calculate average delay by departure hour
hourly_delay = (
    df.groupby("departure_hour")["departure_delay_min"]
    .mean()
    .reset_index()
)

print("\nAVERAGE DEPARTURE DELAY BY HOUR:")
print(hourly_delay)

# Create line chart
plt.figure(figsize=(12, 6))

sns.lineplot(
    data=hourly_delay,
    x="departure_hour",
    y="departure_delay_min",
    marker="o"
)

plt.title("Average Departure Delay by Planned Departure Hour")
plt.xlabel("Departure Hour (24-hour format)")
plt.ylabel("Average Delay (Minutes)")
plt.xticks(range(0, 24))
plt.grid(True)
plt.tight_layout()

plt.savefig("output/hourly_delay.png", dpi=300)
plt.show()

# STEP 9: SEASONAL DELAY ANALYSIS

# Calculate average delay by season
seasonal_delay = (
    df.groupby("season")["departure_delay_min"]
    .agg(["mean", "median", "count"])
    .reset_index()
)

seasonal_delay = seasonal_delay.sort_values(
    by="mean",
    ascending=False
)

print("\nSEASONAL DEPARTURE DELAY ANALYSIS:")
print(seasonal_delay)

# Create bar chart
plt.figure(figsize=(10, 6))

sns.barplot(
    data=seasonal_delay,
    x="season",
    y="mean"
)

plt.title("Average Departure Delay by Season")
plt.xlabel("Season")
plt.ylabel("Average Delay (Minutes)")
plt.tight_layout()

plt.savefig("output/seasonal_delay.png", dpi=300)
plt.show()

# STEP 10: WEATHER CONDITION ANALYSIS

weather_delay = (
    df.groupby("weather_condition")["departure_delay_min"]
    .agg(["mean", "median", "count"])
    .reset_index()
    .sort_values(by="mean", ascending=False)
)

print("\nWEATHER CONDITION DELAY ANALYSIS:")
print(weather_delay)

# Visualisation
plt.figure(figsize=(10, 6))

sns.barplot(
    data=weather_delay,
    x="weather_condition",
    y="mean"
)

plt.title("Average Departure Delay by Weather Condition")
plt.xlabel("Weather Condition")
plt.ylabel("Average Delay (Minutes)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/weather_delay.png", dpi=300)
plt.show()

# STEP 11: STATISTICAL HYPOTHESIS TESTING

# Select two weather groups
clear_delays = df[
    df["weather_condition"] == "Clear"
]["departure_delay_min"]

rainy_delays = df[
    df["weather_condition"].isin(["Rain", "Heavy Rain"])
]["departure_delay_min"]

# Calculate group averages
clear_mean = clear_delays.mean()
rainy_mean = rainy_delays.mean()

# Perform Welch's independent samples t-test
t_stat, p_value = stats.ttest_ind(
    rainy_delays,
    clear_delays,
    equal_var=False
)

# Calculate difference in means
mean_difference = rainy_mean - clear_mean

# Calculate 95% confidence interval
n1 = len(rainy_delays)
n2 = len(clear_delays)

var1 = rainy_delays.var(ddof=1)
var2 = clear_delays.var(ddof=1)

se = ((var1 / n1) + (var2 / n2)) ** 0.5

df_welch = (
    (var1 / n1 + var2 / n2) ** 2
    /
    (
        (var1 / n1) ** 2 / (n1 - 1)
        +
        (var2 / n2) ** 2 / (n2 - 1)
    )
)

critical_value = stats.t.ppf(0.975, df_welch)

lower_ci = mean_difference - critical_value * se
upper_ci = mean_difference + critical_value * se

print("\nSTATISTICAL HYPOTHESIS TESTING")

print("Clear weather average:", round(clear_mean, 2))
print("Rainy weather average:", round(rainy_mean, 2))
print("Mean difference:", round(mean_difference, 2))

print("T-statistic:", round(t_stat, 4))
print("P-value:", p_value)

print(
    "95% Confidence Interval:",
    (round(lower_ci, 2), round(upper_ci, 2))
)

if p_value < 0.05:
    print("Result: Statistically significant difference")
else:
    print("Result: No statistically significant difference")

# STEP 12: TRANSPORT MODE ANALYSIS

transport_delay = (
    df.groupby("transport_mode")["departure_delay_min"]
    .agg(["mean", "median", "count"])
    .reset_index()
    .sort_values(by="mean", ascending=False)
)

print("\nTRANSPORT MODE DELAY ANALYSIS:")
print(transport_delay)

# Visualisation
plt.figure(figsize=(10, 6))

sns.barplot(
    data=transport_delay,
    x="transport_mode",
    y="mean"
)

plt.title("Average Departure Delay by Transport Mode")
plt.xlabel("Transport Mode")
plt.ylabel("Average Delay (Minutes)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/transport_delay.png", dpi=300)
plt.show()

# STEP 13: GROUP SIZE ANALYSIS

# Create group size categories
df["group_size_category"] = pd.cut(
    df["group_size"],
    bins=[0, 10, 20, 30, 50, float("inf")],
    labels=[
        "1-10 People",
        "11-20 People",
        "21-30 People",
        "31-50 People",
        "Above 50 People"
    ]
)

# Calculate average delay
group_delay = (
    df.groupby("group_size_category", observed=False)
    ["departure_delay_min"]
    .agg(["mean", "median", "count"])
    .reset_index()
)

print("\nGROUP SIZE DELAY ANALYSIS:")
print(group_delay)

# Visualisation
plt.figure(figsize=(11, 6))

sns.barplot(
    data=group_delay,
    x="group_size_category",
    y="mean"
)

plt.title("Average Departure Delay by Group Size")
plt.xlabel("Group Size")
plt.ylabel("Average Delay (Minutes)")
plt.xticks(rotation=25)
plt.tight_layout()

plt.savefig("output/group_size_delay.png", dpi=300)
plt.show()

# STEP 14: GUIDE EXPERIENCE ANALYSIS

# Create guide experience categories
df["guide_experience_category"] = pd.cut(
    df["guide_experience_years"],
    bins=[-1, 2, 5, 10, float("inf")],
    labels=[
        "0-2 Years",
        "3-5 Years",
        "6-10 Years",
        "Above 10 Years"
    ]
)

# Calculate average delay
guide_delay = (
    df.groupby("guide_experience_category", observed=False)
    ["departure_delay_min"]
    .agg(["mean", "median", "count"])
    .reset_index()
)

print("\nGUIDE EXPERIENCE DELAY ANALYSIS:")
print(guide_delay)

# Visualisation
plt.figure(figsize=(10, 6))

sns.barplot(
    data=guide_delay,
    x="guide_experience_category",
    y="mean"
)

plt.title("Average Departure Delay by Guide Experience")
plt.xlabel("Guide Experience")
plt.ylabel("Average Delay (Minutes)")
plt.tight_layout()

plt.savefig("output/guide_experience_delay.png", dpi=300)
plt.show()

# STEP 15: DESTINATION-WISE DELAY ANALYSIS

destination_delay = (
    df.groupby("destination")["departure_delay_min"]
    .agg(["mean", "median", "count"])
    .reset_index()
    .sort_values(by="mean", ascending=False)
)

print("\nDESTINATION-WISE DELAY ANALYSIS:")
print(destination_delay)

# Visualisation
plt.figure(figsize=(12, 6))

sns.barplot(
    data=destination_delay,
    x="destination",
    y="mean"
)

plt.title("Average Departure Delay by Destination")
plt.xlabel("Destination")
plt.ylabel("Average Delay (Minutes)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("output/destination_delay.png", dpi=300)
plt.show()