def mark_stats(marks):
    lowest = min(marks)
    highest = max(marks)
    average = sum(marks) / len(marks)
    return (lowest, highest, average)

marks = [78, 92, 65, 88, 54, 71]
low, high, avg = mark_stats(marks)

print("Lowest :", low)
print("Highest:", high)
print("Average:", avg)