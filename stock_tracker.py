def stock_tracker():
    stocks = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "AMZN": 175,
        "MSFT": 320
    }
    
    print("📈 Stock Portfolio Tracker")
    print("-" * 40)
    print("Available Stocks: AAPL, TSLA, GOOGL, AMZN, MSFT")
    print("-" * 40)
    
    total = 0
    while True:
        stock = input("\nEnter stock name (or 'done' to finish): ").upper().strip()
        
        if stock == "DONE":
            break
        elif stock in stocks:
            qty = int(input(f"Enter quantity for {stock}: "))
            value = stocks[stock] * qty
            total += value
            print(f"✅ {stock} x {qty} = ${value}")
        else:
            print("❌ Stock not found! Try again.")
    
    print("-" * 40)
    print(f"💰 Total Investment: ${total}")

stock_tracker()