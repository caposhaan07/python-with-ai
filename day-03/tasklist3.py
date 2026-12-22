import random

nums = [random.randint(1, 100) for _ in range(15)]

seen = []
result = []
for x in nums:
    if x not in seen:
        seen.append(x)
        result.append(x)

print("Original:", nums)
print("Deduped :", result)