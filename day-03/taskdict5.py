roster = {
    "Riya":  {"marks": [88, 92, 79]},
    "Aman":  {"marks": [72, 68, 75]},
    "Sara":  {"marks": [95, 91, 89]},
    "Karan": {"marks": [60, 70, 65]},
}

for name, data in roster.items():
    avg = sum(data["marks"]) / len(data["marks"])
    print(f"{name}: {avg:.2f}")