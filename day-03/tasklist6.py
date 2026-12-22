def second_largest(nums):
    if len(nums) < 2:
        return None

    largest = second = float("-inf")
    for n in nums:
        if n > largest:
            second = largest
            largest = n
        elif n > second and n != largest:
            second = n

    return second if second != float("-inf") else None

data = [12, 45, 7, 45, 89, 23, 89, 56]
print("Second largest:", second_largest(data))  # 56