import pandas as pd

file_path = "reports/price_outliers.csv"
df = pd.read_csv(file_path)

print("\n========== OUTLIER RECORDS BY CROP ==========")

for crop in df["crop_name"].unique():

    crop_data = df[df["crop_name"] == crop]

    print(f"\nCrop: {crop}")
    print("Total flagged records:", len(crop_data))

    print("\nMarket-wise count:")
    print(crop_data["market_name"].value_counts().to_string())

    print("\nFlagged price records:")
    print(
        crop_data[
            ["date", "market_name", "min_price",
             "max_price", "modal_price"]
        ]
        .sort_values("modal_price")
        .to_string(index=False)
    )

print("\n========== OUTLIER INSPECTION COMPLETED ==========")