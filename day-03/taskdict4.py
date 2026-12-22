products = {
    "Laptop": 55000,
    "Mouse": 800,
    "Monitor": 12000,
    "Keyboard": 2500,
    "Headphones": 3500,
}

sorted_products = dict(sorted(products.items(), key=lambda item: item[1], reverse=True))

print(sorted_products)
# {'Laptop': 55000, 'Monitor': 12000, 'Headphones': 3500, 'Keyboard': 2500, 'Mouse': 800}