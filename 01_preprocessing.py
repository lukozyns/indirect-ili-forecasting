import pandas as pd
import numpy as np
from datetime import datetime
import os

# ============================================================
# STEP 0: VERIFY FILE PATHS IN SAMPLE_DATA FOLDER
# ============================================================
folder = "sample_data"
files_needed = ["GT_National.csv", "GT_Ohio.csv", "ILI_National.csv", "cdc_ili_ohio.csv"]

for f in files_needed:
    path = os.path.join(folder, f)
    if not os.path.exists(path):
        print(f"❌ ERROR: Could not find {path}")
        raise FileNotFoundError(f"Missing file: {f}")

print("✅ All files found! Starting preprocessing...")


# ============================================================
# STEP 1: LOAD AND CLEAN CDC DATA (WEEKLY)
# ============================================================
# Skip row 0 because it contains the metadata text header
cdc_us = pd.read_csv(os.path.join(folder, "ILI_National.csv"), skiprows=1)
cdc_ohio = pd.read_csv(os.path.join(folder, "cdc_ili_ohio.csv"), skiprows=1)

# Keep only essential columns for forecasting
cols_to_keep = ["YEAR", "WEEK", "% WEIGHTED ILI", "%UNWEIGHTED ILI"]
cdc_us = cdc_us[cols_to_keep].copy()
cdc_ohio = cdc_ohio[cols_to_keep].copy()

# Create a unified DATE index from YEAR + WEEK
# Week 1 = Jan 1st of that year (standard CDC convention)
def make_date(row):
    return pd.to_datetime(f"{int(row['YEAR'])}-01-01") + pd.Timedelta(weeks=int(row["WEEK"]) - 1)

cdc_us["DATE"] = cdc_us.apply(make_date, axis=1)
cdc_ohio["DATE"] = cdc_ohio.apply(make_date, axis=1)

# Standardize column names (remove spaces/special chars for cleaner code later)
cdc_us.rename(columns={"% WEIGHTED ILI": "ILI_WEIGHTED", "%UNWEIGHTED ILI": "ILI_UNWEIGHTED"}, inplace=True)
cdc_ohio.rename(columns={"% WEIGHTED ILI": "ILI_WEIGHTED", "%UNWEIGHTED ILI": "ILI_UNWEIGHTED"}, inplace=True)

# Set DATE as index and drop rows where ILI is missing (the "X" values become NaN)
cdc_us.set_index("DATE", inplace=True)
cdc_ohio.set_index("DATE", inplace=True)
cdc_us.dropna(subset=["ILI_UNWEIGHTED"], inplace=True)
cdc_ohio.dropna(subset=["ILI_UNWEIGHTED"], inplace=True)


# ============================================================
# STEP 2: LOAD AND CLEAN GOOGLE TRENDS DATA (MONTHLY)
# ============================================================
# FIX: Added skiprows=1 to bypass the "Category: All categories" metadata row
gt_us = pd.read_csv(os.path.join(folder, "GT_National.csv"), skiprows=1)
gt_ohio = pd.read_csv(os.path.join(folder, "GT_Ohio.csv"), skiprows=1)

# Clean up column names by removing the ": (United States)" and ": (Ohio)" suffixes
gt_us.columns = [col.split(":")[0].strip() for col in gt_us.columns]
gt_ohio.columns = [col.split(":")[0].strip() for col in gt_ohio.columns]

# Convert "Month" column to datetime index
gt_us["DATE"] = pd.to_datetime(gt_us["Month"])
gt_ohio["DATE"] = pd.to_datetime(gt_ohio["Month"])

gt_us.set_index("DATE", inplace=True)
gt_ohio.set_index("DATE", inplace=True)
gt_us.drop(columns=["Month"], inplace=True)
gt_ohio.drop(columns=["Month"], inplace=True)

# FIX FOR TYPEERROR: Force all GT columns to be numeric.
# This converts '<1' and other text artifacts into NaN so math works.
gt_us = gt_us.apply(pd.to_numeric, errors='coerce')
gt_ohio = gt_ohio.apply(pd.to_numeric, errors='coerce')


# ============================================================
# STEP 3: FREQUENCY ALIGNMENT (MONTHLY → WEEKLY)
# ============================================================
# CRITICAL ENGINEERING STEP: Interpolate monthly GT data to weekly
# to match CDC resolution without creating artificial step-functions.
def resample_monthly_to_weekly(df):
    """Convert monthly GT data to weekly by reindexing and interpolating."""
    # Reindex to daily first (needed for proper interpolation)
    daily = df.resample("D").ffill()
    # Then interpolate to fill gaps smoothly between months
    daily = daily.interpolate(method="linear")
    # Finally, resample back to weekly (Monday start, matching CDC weeks)
    weekly = daily.resample("W-MON").mean()
    return weekly

gt_us_weekly = resample_monthly_to_weekly(gt_us)
gt_ohio_weekly = resample_monthly_to_weekly(gt_ohio)


# ============================================================
# STEP 4: MERGE DATASETS BY DATE
# ============================================================
# Now both datasets are weekly with DATE as index. Merge on index.
# Use inner join so we only keep weeks where BOTH sources exist.
us_merged = cdc_us.join(gt_us_weekly, how="inner")
ohio_merged = cdc_ohio.join(gt_ohio_weekly, how="inner")

# Sort by date (critical for time-series!)
us_merged.sort_index(inplace=True)
ohio_merged.sort_index(inplace=True)

print(f"\n📊 US merged dataset: {len(us_merged)} weeks, {us_merged.shape[1]} features")
print(f"📊 Ohio merged dataset: {len(ohio_merged)} weeks, {ohio_merged.shape[1]} features")


# ============================================================
# STEP 5: PREVENT DATA LEAKAGE (1-WEEK FEATURE SHIFT)
# ============================================================
# Shift ALL predictor variables down by 1 week so Week X searches
# predict Week X+1 ILI, not Week X ILI.
target_col = "ILI_UNWEIGHTED"
predictor_cols = [c for c in us_merged.columns if c != target_col]

us_shifted = us_merged.copy()
ohio_shifted = ohio_merged.copy()

us_shifted[predictor_cols] = us_shifted[predictor_cols].shift(1)
ohio_shifted[predictor_cols] = ohio_shifted[predictor_cols].shift(1)

# Drop the first row (all NaN after shifting)
us_shifted.dropna(inplace=True)
ohio_shifted.dropna(inplace=True)

print(f"\n🔒 After 1-week leakage prevention shift:")
print(f"   US usable weeks: {len(us_shifted)}")
print(f"   Ohio usable weeks: {len(ohio_shifted)}")


# ============================================================
# STEP 6: SAVE CLEAN DATASETS FOR MODELING
# ============================================================
us_output = os.path.join(folder, "us_clean_shifted.csv")
ohio_output = os.path.join(folder, "ohio_clean_shifted.csv")

us_shifted.to_csv(us_output)
ohio_shifted.to_csv(ohio_output)

print("\n✅ Preprocessing complete!")
print("Saved: us_clean_shifted.csv and ohio_clean_shifted.csv")
print("These files are ready for Random Forest training.")
