
import pandas as pd

file_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\n========== DATASET OVERVIEW ==========")

print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\n========== CROP-WISE RECORDS ==========")
print(df["crop_name"].value_counts())

print("\n========== MARKET COVERAGE ==========")
print("Unique markets:", df["market_id"].nunique())
print(df["market_name"].value_counts())

print("\n========== DATE COVERAGE ==========")
print("Start date:", df["date"].min())
print("End date:", df["date"].max())
print("Unique dates:", df["date"].nunique())

print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())

print("\n========== EXACT DUPLICATES ==========")
print("Exact duplicate rows:", df.duplicated().sum())

print("\n========== PRICE VALIDATION ==========")

invalid_prices = df[
    (df["min_price"] > df["modal_price"]) |
    (df["modal_price"] > df["max_price"]) |
    (df["min_price"] < 0) |
    (df["modal_price"] < 0) |
    (df["max_price"] < 0)
]

print("Invalid price records:", len(invalid_prices))

print("\n========== MULTIPLE OBSERVATIONS ==========")

multiple = (
    df.groupby(
        ["date", "commodity_id", "market_id"]
    )
    .size()
)

print(
    "Date-crop-market combinations with multiple records:",
    (multiple > 1).sum()
)

print("\n========== VALIDATION COMPLETED ==========")
