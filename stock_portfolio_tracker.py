
# ==========================================
# PROJECT: STOCK PORTFOLIO TRACKER
# INTERNSHIP TASK 2
# ==========================================

# Dictionary containing stock names and prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Empty dictionary to store user's portfolio
portfolio = {}

total_investment = 0

print("\n====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

# Display available stocks
print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Take stock details from user
while True:

    stock_name = input(
        "\nEnter stock name (or type 'done' to finish): "
    ).upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Invalid stock name! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        # Store stock quantity
        portfolio[stock_name] = (
            portfolio.get(stock_name, 0) + quantity
        )

        print("Stock added successfully!")

    except ValueError:
        print("Please enter a valid whole number.")

# Display portfolio summary
print("\n====================================")
print("          PORTFOLIO SUMMARY")
print("====================================")

print(f"{'Stock':<12}{'Quantity':<12}{'Price':<10}{'Value'}")
print("-" * 48)

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(
        f"{stock:<12}{quantity:<12}"
        f"${price:<9}${investment}"
    )

print("-" * 48)

print(f"Total Investment Value: ${total_investment}")

# Save portfolio in a text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")
    file.write("======================\n\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        file.write(
            f"{stock} | Quantity: {quantity} | "
            f"Price: ${price} | Value: ${investment}\n"
        )

    file.write(
        f"\nTotal Investment: ${total_investment}\n"
    )

print("\nPortfolio saved successfully in portfolio.txt")

print("\nThank you for using Stock Portfolio Tracker!")
