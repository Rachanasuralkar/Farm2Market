
import os
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
file_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"

df = pd.read_csv(file_path)

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["month"] = df["date"].dt.strftime("%b")

os.makedirs("reports/figures", exist_ok=True)

print("\n========== FARM2MARKET EDA ==========")

# 1. Crop-wise price analysis
crop_summary = (
    df.groupby("crop_name")
    .agg(
        total_records=("modal_price", "count"),
        average_modal_price=("modal_price", "mean"),
        minimum_modal_price=("modal_price", "min"),
        maximum_modal_price=("modal_price", "max")
    )
    .round(2)
    .sort_values("average_modal_price", ascending=False)
)

print("\n========== CROP-WISE PRICE ANALYSIS ==========")
print(crop_summary)

crop_summary.to_csv("reports/crop_price_summary.csv")

# 2. Market-wise price analysis for each crop
market_summary = (
    df.groupby(["crop_name", "market_name"])
    .agg(
        observations=("modal_price", "count"),
        average_modal_price=("modal_price", "mean")
    )
    .round(2)
    .reset_index()
    .sort_values(
        ["crop_name", "average_modal_price"],
        ascending=[True, False]
    )
)

print("\n========== TOP 5 MARKETS FOR EACH CROP ==========")

for crop in df["crop_name"].unique():

    print(f"\n{crop}")

    top_markets = (
        market_summary[
            market_summary["crop_name"] == crop
        ].head(5)
    )

    print(top_markets.to_string(index=False))

market_summary.to_csv("reports/market_price_summary.csv", index=False)

# 3. Monthly price analysis
monthly_summary = (
    df.groupby(["month", "crop_name"])
    .agg(
        average_modal_price=("modal_price", "mean"),
        observations=("modal_price", "count")
    )
    .round(2)
    .reset_index()
)

print("\n========== MONTHLY PRICE ANALYSIS ==========")
print(monthly_summary.to_string(index=False))

monthly_summary.to_csv("reports/monthly_price_summary.csv", index=False)

# 4. Chart: Average modal price by crop
plt.figure(figsize=(10, 6))

crop_summary["average_modal_price"].sort_values().plot(
    kind="barh"
)

plt.title("Average Modal Price by Crop")
plt.xlabel("Average Modal Price")
plt.ylabel("Crop")
plt.tight_layout()

plt.savefig("reports/figures/crop_price_comparison.png")
plt.close()

# 5. Chart: Monthly price trend
monthly_pivot = monthly_summary.pivot(
    index="month",
    columns="crop_name",
    values="average_modal_price"
)

monthly_pivot = monthly_pivot.reindex(["Jan", "Feb", "Mar"])

plt.figure(figsize=(11, 6))

monthly_pivot.plot(marker="o", ax=plt.gca())

plt.title("Monthly Average Modal Price Trends")
plt.xlabel("Month")
plt.ylabel("Average Modal Price")
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/figures/monthly_price_trends.png")
plt.close()

# 6. Chart: Market comparison for Onion
onion_markets = market_summary[
    market_summary["crop_name"] == "Onion"
].sort_values("average_modal_price")

plt.figure(figsize=(11, 6))

plt.barh(
    onion_markets["market_name"],
    onion_markets["average_modal_price"]
)

plt.title("Average Recorded Modal Price of Onion by Market")
plt.xlabel("Average Modal Price")
plt.ylabel("Market")
plt.tight_layout()

plt.savefig("reports/figures/onion_market_comparison.png")
plt.close()

print("\n========== EDA COMPLETED ==========")
print("Summary files saved in reports/")
print("Charts saved in reports/figures/")
