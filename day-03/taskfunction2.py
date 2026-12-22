product = ("Laptop", 55000, 3)  # (name, price, quantity)

# ❌ This raises TypeError: 'tuple' object does not support item assignment
# product[1] = 60000

# ✅ Correct way: create a new tuple
new_product = (product[0], 60000, product[2])

print("Old:", product)
print("New:", new_product)