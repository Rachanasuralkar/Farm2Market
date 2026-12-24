
import pandas as pd

file_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"
df = pd.read_csv(file_path)

groups_to_check = [
    ("Potato", "Pune(Manjri)"),
    ("Tomato", "Pune"),
    ("Tomato", "Pune(Moshi)")
]

outliers = pd.read_csv("reports/market_wise_outlier_records.csv")

print("\n========== DETAILED MARKET OUTLIER INVESTIGATION ==========")

for crop, market in groups_to_check:

    group = df[
        (df["crop_name"] == crop) &
        (df["market_name"] == market)
    ].copy()

    prices = group["modal_price"]

    q1 = prices.quantile(0.25)
    median = prices.median()
    q3 = prices.quantile(0.75)
    iqr = q3 - q1

    print(f"\nCrop: {crop} | Market: {market}")
    print("Observations:", len(group))
    print("Minimum:", prices.min())
    print("Q1:", q1)
    print("Median:", median)
    print("Q3:", q3)
    print("Maximum:", prices.max())
    print("IQR:", iqr)

    print("\nMost frequent modal prices:")
    print(prices.value_counts().head(10).to_string())

    flagged = outliers[
        (outliers["crop_name"] == crop) &
        (outliers["market_name"] == market)
    ]

    print("\nFlagged records:")
    if flagged.empty:
        print("No flagged records.")
    else:
        print(
            flagged[
                ["date", "min_price", "max_price", "modal_price"]
            ].sort_values("date").to_string(index=False)
        )

print("\n========== INVESTIGATION COMPLETED ==========")
