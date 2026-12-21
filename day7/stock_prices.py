stock_prices = [4, 6, 7, 9, 2, 5]

min_price = stock_prices[0]
buy_day = 0
best_day_buy = 0
best_day_sell = 0
max_profit = 0

for i in range(1, len(stock_prices)):

    profit = stock_prices[i] - min_price

    if profit > max_profit:
        max_profit = profit
        best_day_buy = buy_day
        best_day_sell = i

    if stock_prices[i] < min_price:
        min_price = stock_prices[i]
        buy_day = i

print("Best day to buy:", best_day_buy + 1)
print("Best day to sell:", best_day_sell + 1)
print("Maximum profit:", max_profit)