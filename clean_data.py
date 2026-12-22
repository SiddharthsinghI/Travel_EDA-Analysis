import pandas as pd
import numpy as np

# Load raw dataset
df = pd.read_csv("data/travel_tours_raw_synthetic.csv")

print("Dataset loaded successfully!")

print("Dataset shape:", df.shape)

print(df.head())
# Check column information
print("\nDATA INFORMATION")
df.info()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE BOOKING IDs")
print(df["booking_id"].duplicated().sum())

# Check statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())
print("\nBEFORE DUPLICATE REMOVAL:", df.shape)

df = df.drop_duplicates(
    subset="booking_id",
    keep="first"
)

print("AFTER DUPLICATE REMOVAL:", df.shape)
print(df.isnull().sum())
# Fill missing group sizes using median
df["group_size"] = df["group_size"].fillna(
    df["group_size"].median()
)

# Fill missing guide experience using median
df["guide_experience_years"] = df[
    "guide_experience_years"
].fillna(
    df["guide_experience_years"].median()
)

# Fill missing weather with Unknown
df["weather_condition"] = df[
    "weather_condition"
].fillna("Unknown")

df["destination"] = (
    df["destination"]
    .astype("string")
    .str.strip()
    .str.title()
)

print(df["destination"].unique())

date_columns = [
    "departure_date",
    "planned_departure",
    "actual_departure"
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        errors="coerce"
    )

print(df[date_columns].dtypes)
print("\nFINAL DATA QUALITY CHECK")

print("Total records:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate booking IDs:")
print(df["booking_id"].duplicated().sum())

print("\nData types:")
print(df.dtypes)
df.to_csv(
    "output/travel_tours_cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")

# ==========================================
# STEP 12: CLEANED DATASET VERIFICATION
# ==========================================

print("\n========== DATA QUALITY AUDIT ==========")

# 1. Dataset dimensions
print("\n1. DATASET DIMENSIONS")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 2. Duplicate booking IDs
print("\n2. DUPLICATE CHECK")
print(
    "Duplicate Booking IDs:",
    df["booking_id"].duplicated().sum()
)

# 3. Missing values
print("\n3. MISSING VALUE CHECK")
print(df.isnull().sum())

# 4. Data types
print("\n4. DATA TYPES")
print(df.dtypes)

# 5. Unique destinations
print("\n5. DESTINATIONS")
print(df["destination"].unique())

# 6. Numerical validation
print("\n6. NUMERICAL VALIDATION")
print(df[[
    "group_size",
    "guide_experience_years",
    "departure_delay_min"
]].describe())

# 7. Date validation
print("\n7. DATE VALIDATION")
print("Invalid departure dates:",
      df["departure_date"].isnull().sum())

# 8. Final status
print("\n========== FINAL STATUS ==========")

if (
    df["booking_id"].duplicated().sum() == 0
    and df["group_size"].isnull().sum() == 0
    and df["guide_experience_years"].isnull().sum() == 0
    and df["weather_condition"].isnull().sum() == 0
):
    print("DATA CLEANING VERIFICATION PASSED")
else:
    print("DATA QUALITY ISSUES FOUND")

    # Check invalid group sizes
print("Invalid group sizes:",
      (df["group_size"] <= 0).sum())

# Check negative guide experience
print("Negative guide experience:",
      (df["guide_experience_years"] < 0).sum())

# Check negative planned duration
print("Invalid planned durations:",
      (df["planned_duration_min"] <= 0).sum())

# Check invalid delay values
print("Missing delay values:",
      df["departure_delay_min"].isnull().sum())

calculated_delay = (
    (df["actual_departure"] -
     df["planned_departure"])
    .dt.total_seconds() / 60
)

difference = (
    calculated_delay -
    df["departure_delay_min"]
).abs()

print("Timestamp mismatches:", (difference > 0.01).sum())

raw_df = pd.read_csv(
    "data/travel_tours_raw_synthetic.csv"
)

clean_df = pd.read_csv(
    "output/travel_tours_cleaned.csv"
)

print("RAW DATASET")
print(raw_df.shape)

print("\nCLEANED DATASET")
print(clean_df.shape)

print("\nRECORDS REMOVED")
print(len(raw_df) - len(clean_df))