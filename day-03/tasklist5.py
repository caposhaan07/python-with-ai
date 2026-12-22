students = [("Riya", 88), ("Aman", 95), ("Sara", 72), ("Karan", 91)]

students_sorted = sorted(students, key=lambda s: s[1], reverse=True)
print(students_sorted)
# [('Aman', 95), ('Karan', 91), ('Riya', 88), ('Sara', 72)]