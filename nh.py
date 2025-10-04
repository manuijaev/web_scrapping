import requests
import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
from datetime import datetime
API_URL = "https://fakestoreapi.com/products"
FROM_CURRENCY = "USD"
TO_CURRENCY = "KES"
EXCHANGE_RATE_API = f"https://open.er-api.com/v6/latest/{FROM_CURRENCY}"
def fetch_products():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print("Error fetching products:", e)
        return []
def get_exchange_rate(target_currency):
    try:
        response = requests.get(EXCHANGE_RATE_API, timeout=10)
        response.raise_for_status()
        data = response.json()
        rate = data["rates"].get(target_currency)
        if rate:
            return rate
        else:
            print(f"Currency {target_currency} not found. Using mock rate.")
            return 145.00 
    except requests.RequestException as e:
        print("Error fetching exchange rate:", e)
        return 145.00  
def main():
    print("Fetching products from Fake Store API...")
    products = fetch_products()
    if not products:
        print("No products retrieved.")
        return

    print(f"Fetched {len(products)} products successfully!")

    print("\n Fetching exchange rate...")
    rate = get_exchange_rate(TO_CURRENCY)
    print(f"1 {FROM_CURRENCY} = {rate:.2f} {TO_CURRENCY}")

    df = pd.DataFrame(products)[["title", "price", "category"]]
    df.rename(columns={"title": "Product", "price": f"Price_{FROM_CURRENCY}"}, inplace=True)

    df[f"Price_{TO_CURRENCY}"] = (df[f"Price_{FROM_CURRENCY}"] * rate).round(2)

    df["Timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    filename = f"fakestore_prices_{TO_CURRENCY}.csv"
    df.to_csv(filename, index=False)
    print(f"\n Data saved to '{filename}'")

    print("\n Converted Prices Table:\n")
    print(tabulate(df.head(10), headers="keys", tablefmt="fancy_grid", showindex=False))

    plt.figure(figsize=(10, 5))
    plt.bar(df["Product"][:10], df[f"Price_{FROM_CURRENCY}"][:10], label=f"Price ({FROM_CURRENCY})")
    plt.bar(df["Product"][:10], df[f"Price_{TO_CURRENCY}"][:10], alpha=0.7, label=f"Price ({TO_CURRENCY})")
    plt.xticks(rotation=75, ha="right")
    plt.title(f"Product Prices: {FROM_CURRENCY} vs {TO_CURRENCY}")
    plt.xlabel("Product Name")
    plt.ylabel("Price")
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
filename = f"fakestore_prices_{TO_CURRENCY}.csv"
df.to_csv(filename, index=False)
print(f"\nData saved to '{filename}'")
print("\nReading data from saved CSV...\n")
data_from_csv = pd.read_csv(filename)
print(tabulate(data_from_csv.head(10), headers="keys", tablefmt="fancy_grid", showindex=False))



