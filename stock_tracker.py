stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 400
}
 
total_value = 0

n = int(input("How many stocks do you want to enter? "))

for i in range(n):
    stock = input("Enter stock name: ").upper()
    qty = int(input("Enter quantity: "))

    if stock in stocks:
        total_value += stocks[stock] * qty
    else:
        print("Stock not found!")

print("Total Portfolio Value =", total_value)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Portfolio Value = {total_value}")