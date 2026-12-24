import pandas as pd

file_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"
df = pd.read_csv(file_path)

print("\n========== OUTLIER DETECTION ==========")

outlier_reports = []

for crop in df["crop_name"].unique():

    crop_data = df[df["crop_name"] == crop].copy()

    q1 = crop_data["modal_price"].quantile(0.25)
    q3 = crop_data["modal_price"].quantile(0.75)

    iqr = q3 - q1

    lower_limit = q1 - (1.5 * iqr)
    upper_limit = q3 + (1.5 * iqr)

    crop_data["is_outlier"] = (
        (crop_data["modal_price"] < lower_limit) |
        (crop_data["modal_price"] > upper_limit)
    )

    outliers = crop_data[crop_data["is_outlier"]].copy()

    print(f"\nCrop: {crop}")
    print(f"Total records: {len(crop_data)}")
    print(f"Lower limit: {lower_limit:.2f}")
    print(f"Upper limit: {upper_limit:.2f}")
    print(f"Outlier records: {len(outliers)}")

    outlier_reports.append(outliers)

if outlier_reports:
    final_outliers = pd.concat(outlier_reports, ignore_index=True)

    final_outliers.to_csv(
        "reports/price_outliers.csv",
        index=False
    )

    print("\nOutlier report saved to reports/price_outliers.csv")

print("\n========== COMPLETED ==========")