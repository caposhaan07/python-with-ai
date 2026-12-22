words = ["apple", "banana", "apricot", "berry", "cherry", "avocado", "blueberry"]

grouped = {}
for word in words:
    grouped.setdefault(word[0], []).append(word)

print(grouped)
# {'a': ['apple', 'apricot', 'avocado'], 'b': ['banana', 'berry', 'blueberry'], 'c': ['cherry']}