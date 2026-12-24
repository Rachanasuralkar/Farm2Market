
import pandas as pd

file_path = "data/raw/mandi_pune_all_markets_q1_2025_raw.csv"

df = pd.read_csv(file_path)

# Find repeated crop-market-date combinations
duplicate_columns = [
    "date",
    "commodity_id",
    "market_id"
]

duplicates = df[
    df.duplicated(
        subset=duplicate_columns,
        keep=False
    )
].copy()

print("Total raw records:", len(df))
print("Rows in repeated combinations:", len(duplicates))

print("\n========== REPEATED RECORD SUMMARY ==========")

summary = (
    duplicates.groupby(
        ["crop_name", "market_name"]
    )
    .size()
    .reset_index(name="repeated_rows")
)

print(summary.to_string(index=False))

print("\n========== DETAILED WHEAT RECORDS ==========")

wheat = duplicates[
    duplicates["crop_name"] == "Wheat"
]

print(
    wheat[
        [
            "date",
            "market_name",
            "min_price",
            "max_price",
            "modal_price"
        ]
    ].to_string(index=False)
)

print("\n========== INSPECTION COMPLETED ==========")
