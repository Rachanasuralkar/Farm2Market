
import pandas as pd

file_path = "data/raw/mandi_pune_all_markets_q1_2025_raw.csv"

df = pd.read_csv(file_path)

print("========== EXACT DUPLICATE CHECK ==========")

exact_duplicates = df[df.duplicated(keep=False)]

print("Total raw records:", len(df))
print("Rows involved in exact duplicates:", len(exact_duplicates))
print("Number of exact duplicate rows to remove:",
      df.duplicated().sum())

if not exact_duplicates.empty:
    print("\nExact duplicate records:")
    print(exact_duplicates.to_string(index=False))

# Remove only completely identical rows
clean_df = df.drop_duplicates().copy()

output_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"

clean_df.to_csv(output_path, index=False)

print("\n========== FINAL DATASET ==========")
print("Original records:", len(df))
print("Records after exact duplicate removal:", len(clean_df))
print("Records removed:", len(df) - len(clean_df))

print("\nCrop-wise records:")
print(clean_df["crop_name"].value_counts())

print("\nSaved to:", output_path)
