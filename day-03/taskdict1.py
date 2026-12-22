marks = {
    "Riya": 88,
    "Aman": 72,
    "Sara": 91,
    "Karan": 65,
    "Meera": 79,
    "Vikram": 55,
}

above_75 = {name: score for name, score in marks.items() if score > 75}

print(above_75)
# {'Riya': 88, 'Sara': 91, 'Meera': 79}