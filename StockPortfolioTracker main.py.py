
import csv

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOG": 150,
    "AMZN": 200
}

portfolio = []
total_investment = 0

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print("\nEnter DONE when you finish adding stocks.")

while True:
    stock_name = input("\nEnter stock name: ").upper().strip()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Please enter a valid whole number.")
        continue

    price = stock_prices[stock_name]
    investment_value = price * quantity

    portfolio.append({
        "Stock": stock_name,
        "Price": price,
        "Quantity": quantity,
        "Investment Value": investment_value
    })

    total_investment += investment_value

    print("Stock added successfully!")

print("\n====================================")
print("         PORTFOLIO SUMMARY")
print("====================================")

if not portfolio:
    print("No stocks were added.")
else:
    for item in portfolio:
        print(
            f"{item['Stock']} : "
            f"${item['Price']} x {item['Quantity']} "
            f"= ${item['Investment Value']}"
        )

    print("------------------------------------")
    print(f"Total Investment: ${total_investment}")

    # Save portfolio details to CSV
    with open("portfolio.csv", "w", newline="") as file:
        fieldnames = [
            "Stock",
            "Price",
            "Quantity",
            "Investment Value"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(portfolio)

        writer.writerow({
            "Stock": "TOTAL",
            "Price": "",
            "Quantity": "",
            "Investment Value": total_investment
        })

    print("\nPortfolio saved successfully in portfolio.csv!")

print("\nThank you for using Stock Portfolio Tracker!")
