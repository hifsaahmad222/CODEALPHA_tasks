stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140
}
total_invesment = 0

stock_name = input("enter stock name (AAPL, TSLA, GOOGL): ").upper()
quantity = int(input("enter quantity:"))
if stock_name in stocks:
    total_invesment=stocks[stock_name] * quantity
    print("\nStock: ",stock_name)
    print("Price:",stocks[stock_name])
    print("Quantity: ",quantity)
    print("Total Invesment: ",total_invesment)
else:
    print("stock not found")