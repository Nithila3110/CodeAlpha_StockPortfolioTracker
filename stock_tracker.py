# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 300,
    "AMZN": 200
}

total_investment = 0
portfolio_data = []

print("===== STOCK PORTFOLIO TRACKER =====\n")

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

print()

num_stocks = int(input("How many different stocks do you own? "))

for i in range(num_stocks):

    print(f"\nStock {i + 1}")

    # Validate stock name
    while True:
        stock_name = input("Enter stock name: ").upper()

        if stock_name in stock_prices:
            break

        print(" Invalid stock name! Please choose from the available stocks.")

    # Validate quantity
    while True:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            break

        print(" Invalid quantity! Please enter a positive number.")

    price = stock_prices[stock_name]
    investment = price * quantity
    total_investment += investment

    portfolio_data.append([stock_name, quantity, investment])

    print(f" {stock_name} -> {quantity} shares × ${price} = ${investment}")

print("\n===== PORTFOLIO SUMMARY =====")

for stock, quantity, investment in portfolio_data:
    print(f"{stock}: {quantity} shares = ${investment}")

print(f"\n Total Investment Value = ${total_investment}")

# Save to CSV file
with open("portfolio.csv", "w") as file:
    file.write("Stock,Quantity,Investment\n")

    for stock, quantity, investment in portfolio_data:
        file.write(f"{stock},{quantity},{investment}\n")

    file.write(f"\nTotal Investment Value,,{total_investment}")

print("\n Portfolio saved successfully in 'portfolio.csv'")