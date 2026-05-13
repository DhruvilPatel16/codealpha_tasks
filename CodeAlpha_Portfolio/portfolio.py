stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 300,
    "AMZN": 200
}

portfolio = {}
total_investment = 0

print("Stock Portfolio Tracker")

n = int(input("Enter number of stocks you want to add: "))

for i in range(n):
    stock = input("Enter stock name (e.g., AAPL): ").upper()
    
    if stock not in stock_prices:
        print("Stock not found! Skipping...")
        continue
    
    quantity = int(input("Enter quantity: "))
    portfolio[stock] = quantity

print("\nPortfolio Summary:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    
    print(f"{stock} → {qty} shares × ${price} = ${value}")

print(f"\n Total Investment Value: ${total_investment}")

choice = input("Do you want to save to file? (yes/no): ").lower()

if choice == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(f"{stock} → {qty} × {price} = {value}\n")
        
        file.write(f"\nTotal Investment: {total_investment}")
    
    print("Data saved to portfolio.txt")