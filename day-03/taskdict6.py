employees = {
    "Riya": "Engineering",
    "Aman": "Sales",
    "Sara": "Design",
    "Karan": "HR",
}

# pop() with default — never raises KeyError
removed = employees.pop("Aman", None)
print("Removed Aman:", removed)        # Sales

removed = employees.pop("Zara", None)
print("Removed Zara:", removed)        # None (didn't exist, no error)

# del only if the key exists
if "Sara" in employees:
    del employees["Sara"]
    print("Deleted Sara")

if "Zara" in employees:
    del employees["Zara"]
else:
    print("Zara not present — skipped del safely")

print("Remaining:", employees)
# {'Riya': 'Engineering', 'Karan': 'HR'}