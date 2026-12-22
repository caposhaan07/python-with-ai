keys   = ["name", "age", "city", "role"]
values = ["Riya", 28, "Delhi", "Engineer"]

person = dict(zip(keys, values))
print("Before:", person)
# {'name': 'Riya', 'age': 28, 'city': 'Delhi', 'role': 'Engineer'}

person["email"] = "riya@example.com"
print("After :", person)
# {'name': 'Riya', 'age': 28, 'city': 'Delhi', 'role': 'Engineer', 'email': 'riya@example.com'}