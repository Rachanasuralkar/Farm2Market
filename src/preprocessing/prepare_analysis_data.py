
import os
import pandas as pd

INPUT_FILE = "data/raw/mandi_pune_all_markets_q1_2025.csv"
OUTPUT_FILE = "data/processed/mandi_prices_analysis_ready.csv"

df = pd.read_csv(INPUT_FILE)

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce", utc=True)

# Check basic price validity
df["price_valid"] = (
    (df["min_price"] >= 0) &
    (df["modal_price"] >= 0) &
    (df["max_price"] >= 0) &
    (df["min_price"] <= df["modal_price"]) &
    (df["modal_price"] <= df["max_price"])
)

# Identify repeated crop-market-date combinations
group_counts = df.groupby(
    ["date", "commodity_id", "market_id"]
)["modal_price"].transform("size")

df["multiple_observations_same_day"] = group_counts > 1

# Flag unusually high prices for manual review
df["high_price_review"] = df["modal_price"] > 5000

# Assign quality status without deleting records
df["quality_status"] = "Retained"

df.loc[
    ~df["price_valid"],
    "quality_status"
] = "Invalid_price_check"

df.loc[
    df["high_price_review"] & df["price_valid"],
    "quality_status"
] = "Manual_price_review"

# Save processed dataset
os.makedirs("data/processed", exist_ok=True)

df.to_csv(OUTPUT_FILE, index=False)

print("\n========== DATA PREPARATION SUMMARY ==========")
print("Original records:", len(df))
print("Invalid price records:", (~df["price_valid"]).sum())
print("High-price records requiring review:", df["high_price_review"].sum())
print(
    "Records with multiple observations on same day:",
    df["multiple_observations_same_day"].sum()
)
print("\nQuality status:")
print(df["quality_status"].value_counts())

print("\nSaved:", OUTPUT_FILE)
print("\n========== DATA PREPARATION COMPLETED ==========")
