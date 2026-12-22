def to_frozenset(items):
    return frozenset(items)

result = to_frozenset([1, 2, 2, 3, 4, 4, 5])

print(result)             # frozenset({1, 2, 3, 4, 5})
print(type(result))       # <class 'frozenset'>

# Can be used as a dict key:
cache = {result: "computed_value"}
print(cache)