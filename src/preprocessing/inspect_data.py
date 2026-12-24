
import pandas as pd

print("=" * 60)
print("       FARM2MARKET - DATASET INSPECTION")
print("=" * 60)

# 1. Load dataset
df = pd.read_csv("data/raw/mandi_prices.csv")

print("\n1. FIRST 5 RECORDS")
print(df.head())

# 2. Dataset dimensions
print("\n2. DATASET SHAPE")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 3. Column names
print("\n3. COLUMN NAMES")
print(df.columns.tolist())

# 4. Missing values
print("\n4. MISSING VALUES")
print(df.isnull().sum())

# 5. Duplicate records
print("\n5. DUPLICATE RECORDS")
print("Total Duplicates:", df.duplicated().sum())

# 6. State analysis
print("\n6. STATE ANALYSIS")
print("Total States:", df["State"].nunique())
print(df["State"].value_counts())

# 7. Commodity analysis
print("\n7. COMMODITY ANALYSIS")
print("Total Commodities:", df["Commodity"].nunique())
print(df["Commodity"].value_counts().head(20))

# 8. Target crop availability
print("\n8. TARGET CROP AVAILABILITY")

target_crops = {
    "Onion": ["Onion"],
    "Tomato": ["Tomato"],
    "Soybean": ["Soybean", "Soyabean"],
    "Cotton": ["Cotton"],
    "Wheat": ["Wheat"],
    "Potato": ["Potato"]
}

for crop, names in target_crops.items():

    matching = df[
        df["Commodity"].str.contains(
            "|".join(names),
            case=False,
            na=False,
            regex=True
        )
    ]

    print(crop, ":", len(matching), "records")

# 9. Date analysis
print("\n9. DATE ANALYSIS")

df["Arrival_Date"] = pd.to_datetime(
    df["Arrival_Date"],
    dayfirst=True,
    errors="coerce"
)

print("Start Date:", df["Arrival_Date"].min())
print("End Date:", df["Arrival_Date"].max())
print("Unique Dates:", df["Arrival_Date"].nunique())
print("Invalid Dates:", df["Arrival_Date"].isnull().sum())

# 10. Modal price statistics
print("\n10. MODAL PRICE STATISTICS")

df["Modal_x0020_Price"] = pd.to_numeric(
    df["Modal_x0020_Price"],
    errors="coerce"
)

print(df["Modal_x0020_Price"].describe())

print("\n" + "=" * 60)
print("       DATASET INSPECTION COMPLETED")
print("=" * 60)
