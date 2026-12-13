nums = [3, 5, 3, 8, 5, 3, 9]

count = {}

for n in nums:
    if n in count:
        count[n] += 1
    else:
        count[n] = 1

print("Counts:", count)
print("Unique numbers:", list(count.keys()))

most_common = None
highest = 0

for n, c in count.items():
    if c > highest:
        highest = c
        most_common = n

print("Most frequent:", most_common, "(appears", highest, "times)")