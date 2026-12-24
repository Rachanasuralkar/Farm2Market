
import os
import pandas as pd
import mysql.connector
from dotenv import load_dotenv

# Load database credentials
load_dotenv()

CSV_PATH = "data/processed/mandi_prices_analysis_ready.csv"

# Read CSV
df = pd.read_csv(CSV_PATH)

# Convert UTC dates to MySQL DATE values
df["date"] = pd.to_datetime(
    df["date"], utc=True
).dt.date

# Connect to MySQL
connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", 3306)),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = connection.cursor()

try:
    # Prevent accidental duplicate imports
    cursor.execute("SELECT COUNT(*) FROM market_prices")
    existing_records = cursor.fetchone()[0]

    if existing_records > 0:
        raise Exception(
            f"market_prices already contains {existing_records} records. "
            "Import stopped to prevent duplicate data."
        )

    insert_query = """
        INSERT INTO market_prices
        (price_date, commodity_id, market_id,
         min_price, max_price, modal_price)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    records = [
        (
            row.date,
            int(row.commodity_id),
            int(row.market_id),
            float(row.min_price),
            float(row.max_price),
            float(row.modal_price)
        )
        for row in df.itertuples(index=False)
    ]

    cursor.executemany(insert_query, records)
    connection.commit()

    print("Data imported successfully!")
    print("CSV records:", len(df))
    print("Inserted records:", cursor.rowcount)

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()
