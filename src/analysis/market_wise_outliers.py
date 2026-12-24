
import os
import pandas as pd

file_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"
df = pd.read_csv(file_path)

os.makedirs("reports", exist_ok=True)

MIN_OBSERVATIONS = 10

outlier_records = []
summary_records = []

print("\n========== MARKET-WISE OUTLIER ANALYSIS ==========")

for (crop, market), group in df.groupby(
    ["crop_name", "market_name"]
):
    prices = group["modal_price"]

    count = len(prices)

    if count < MIN_OBSERVATIONS:
        summary_records.append({
            "crop_name": crop,
            "market_name": market,
            "observations": count,
            "lower_limit": None,
            "upper_limit": None,
            "outlier_count": None,
            "status": "Insufficient observations"
        })
        continue

    q1 = prices.quantile(0.25)
    q3 = prices.quantile(0.75)
    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    flagged = group[
        (prices < lower_limit) |
        (prices > upper_limit)
    ].copy()

    flagged["lower_limit"] = lower_limit
    flagged["upper_limit"] = upper_limit

    outlier_records.extend(flagged.to_dict("records"))

    summary_records.append({
        "crop_name": crop,
        "market_name": market,
        "observations": count,
        "lower_limit": round(lower_limit, 2),
        "upper_limit": round(upper_limit, 2),
        "outlier_count": len(flagged),
        "status": "Analysed"
    })

summary_df = pd.DataFrame(summary_records)
outliers_df = pd.DataFrame(outlier_records)

summary_df.to_csv(
    "reports/market_wise_outlier_summary.csv",
    index=False
)

outliers_df.to_csv(
    "reports/market_wise_outlier_records.csv",
    index=False
)

print("\n========== MARKET-WISE SUMMARY ==========")
print(summary_df.to_string(index=False))

print("\nTotal market-crop groups:", len(summary_df))
print(
    "Groups with insufficient observations:",
    (summary_df["status"] == "Insufficient observations").sum()
)
print("Market-specific outliers:", len(outliers_df))

print("\nReports saved in reports/")
print("1. market_wise_outlier_summary.csv")
print("2. market_wise_outlier_records.csv")

print("\n========== ANALYSIS COMPLETED ==========")
