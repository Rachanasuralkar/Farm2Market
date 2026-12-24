import pandas as pd

file_path = "data/raw/mandi_pune_all_markets_q1_2025.csv"
df = pd.read_csv(file_path)

print("\n========== HIGHEST TOMATO PRICES ==========")

tomato = df[df["crop_name"] == "Tomato"].copy()

top_prices = tomato.sort_values(
    by="modal_price",
    ascending=False
)

print(
    top_prices[
        ["date", "market_name", "min_price", "max_price", "modal_price"]
    ].head(15).to_string(index=False)
)

print("\n========== TOMATO PRICE STATISTICS ==========")

print(tomato["modal_price"].describe())

print("\n========== RECORDS ABOVE ₹5,000 ==========")

unusual = tomato[tomato["modal_price"] > 5000]

if unusual.empty:
    print("No records found above ₹5,000.")
else:
    print(
        unusual[
            ["date", "market_name", "min_price", "max_price", "modal_price"]
        ].to_string(index=False)
    )

print("\n========== INVESTIGATION COMPLETED ==========")