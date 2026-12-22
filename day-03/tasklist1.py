prices = [120, 45, 310, 89, 250, 60, 400, 75, 180, 95]

avg = sum(prices) / len(prices)
above_avg = [p for p in prices if p > avg]

print("Prices:", prices)
print("Average:", avg)
print("Above average:", above_avg)