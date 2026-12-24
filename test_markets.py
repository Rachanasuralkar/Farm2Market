
import os
import requests
from dotenv import load_dotenv

# Load API token
load_dotenv()

API_TOKEN = os.getenv("CEDA_API_TOKEN")

print("Token loaded:", API_TOKEN is not None)
print("Token length:", len(API_TOKEN) if API_TOKEN else 0)

API_TOKEN = os.getenv("CEDA_API_TOKEN")

# API endpoint
url = "https://api.ceda.ashoka.edu.in/v1/agmarknet/markets"

# Request headers
headers = {
    "accept": "application/json",
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}

# Request parameters: Onion in Pune, Maharashtra
payload = {
    "commodity_id": 23,
    "state_id": 27,
    "district_id": 521,
    "indicator": "price"
}

try:
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=30
    )

    print("Status Code:", response.status_code)
    response.raise_for_status()

    result = response.json()
    markets = result.get("output", {}).get("data", [])

    if markets:
        print("\nMarkets found:", len(markets))

        for market in markets:
            print(
                "Market:", market["market_name"],
                "| Market ID:", market["market_id"]
            )
    else:
        print("No market records returned.")
        print(result)

except requests.exceptions.RequestException as error:
    print("API Request Error:", error)
