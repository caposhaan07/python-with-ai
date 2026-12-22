employees = ["Riya", "Aman", "Sara", "Karan"]
salaries  = [55000, 72000, 48000, 61000]

for name, salary in zip(employees, salaries):
    print(f"{name}: ₹{salary:,}")