
import pandas as pd

file_path = "data/raw/mandi_historical_prices.csv"

df = pd.read_csv(file_path)

# Convert date column
df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\n========== DATASET OVERVIEW ==========")
print("Total records:", len(df))
print("Total columns:", len(df.columns))
print("\nColumns:")
print(df.columns.tolist())

print("\n========== CROP-WISE RECORDS ==========")
print(df["crop_name"].value_counts())

print("\n========== DATE COVERAGE ==========")
print("Start date:", df["date"].min())
print("End date:", df["date"].max())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== DUPLICATE RECORDS ==========")
duplicate_columns = ["date", "commodity_id", "market_id"]
print("Duplicate records:", df.duplicated(subset=duplicate_columns).sum())

print("\n========== PRICE VALIDATION ==========")
invalid_prices = df[
    (df["min_price"] > df["modal_price"]) |
    (df["modal_price"] > df["max_price"])
]

print("Invalid price records:", len(invalid_prices))

print("\n========== PRICE SUMMARY ==========")
print(
    df.groupby("crop_name")[
        ["min_price", "max_price", "modal_price"]
    ].describe()
)

print("\n========== VALIDATION COMPLETED ==========")
