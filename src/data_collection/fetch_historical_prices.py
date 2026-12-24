
import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("CEDA_API_KEY")

URL = "https://api.ceda.ashoka.edu.in/v1/agmarknet/prices"

CROPS = {
    "Wheat": 1,
    "Soyabean": 13,
    "Cotton": 15,
    "Onion": 23,
    "Potato": 24,
    "Tomato": 78
}

STATE_ID = 27
DISTRICT_ID = 521

MARKETS = {
    3110: "Pune(Hadapsar)",
    577: "Manchar",
    2495: "Pune(Khadiki)",
    1456: "Nira",
    576: "Baramati",
    1827: "Shirur",
    2492: "Junnar(Otur)",
    3960: "Junnar(Narayangaon)",
    2385: "Mulshi",
    172: "Pune",
    1454: "Dound",
    2493: "Khed(Chakan)",
    4752: "Pune(Moshi)",
    4751: "Pune(Manjri)",
    2494: "Pune(Pimpri)",
    173: "Khed",
    3958: "Junnar(Alephata)",
    1455: "Junnar",
    1171: "Indapur"
}

FROM_DATE = "2025-01-01"
TO_DATE = "2025-03-31"

if not API_KEY:
    raise ValueError("CEDA_API_KEY not found in .env file")

headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

all_records = []

for crop_name, commodity_id in CROPS.items():

    print(f"\nFetching {crop_name}...")

    payload = {
        "commodity_id": commodity_id,
        "state_id": STATE_ID,
        "district_id": [DISTRICT_ID],
        "market_id": list(MARKETS.keys()),
        "from_date": FROM_DATE,
        "to_date": TO_DATE
    }

    try:
        response = requests.post(
            URL,
            headers=headers,
            json=payload,
            timeout=60
        )

        response.raise_for_status()

        result = response.json()
        records = result.get("output", {}).get("data", [])

        for record in records:
            record["crop_name"] = crop_name
            record["market_name"] = MARKETS.get(
                record.get("market_id"), "Unknown"
            )

        all_records.extend(records)

        print("Records received:", len(records))

    except requests.exceptions.RequestException as error:
        print(f"Request failed for {crop_name}: {error}")

    time.sleep(2)


if all_records:

    df = pd.DataFrame(all_records)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Save original API records before removing duplicates
    raw_path = "data/raw/mandi_pune_all_markets_q1_2025_raw.csv"
    os.makedirs("data/raw", exist_ok=True)
    df.to_csv(raw_path, index=False)

    print("\n========== DUPLICATE INVESTIGATION ==========")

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
    ].sort_values(duplicate_columns)

    print("Original API records:", len(df))
    print("Duplicate rows involved:", len(duplicates))

    if not duplicates.empty:
        print("\nDuplicate records:")
        print(duplicates.to_string(index=False))

    # Remove duplicates for the clean dataset
    clean_df = df.drop_duplicates(
        subset=duplicate_columns,
        keep="first"
    )

    output_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"

    clean_df.to_csv(output_path, index=False)

    print("\n========== COLLECTION SUMMARY ==========")
    print("Original records:", len(df))
    print("Clean records:", len(clean_df))
    print("Removed records:", len(df) - len(clean_df))

    print("\nCrop-wise records:")
    print(clean_df["crop_name"].value_counts())

    print("\nMarket-wise records:")
    print(clean_df["market_name"].value_counts())

    print("\nRaw data saved to:", raw_path)
    print("Clean data saved to:", output_path)

else:
    print("\nNo records collected. Check API responses.")
