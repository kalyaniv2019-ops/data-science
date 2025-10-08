def avg_stock_price(prices):
    total = sum(prices)         
    n_days = len(prices)       
    average = total / n_days   
    return average


stock_prices = [100, 102, 98, 105, 110]


avg_price = avg_stock_price(stock_prices)


print("Average stock price:", avg_price)