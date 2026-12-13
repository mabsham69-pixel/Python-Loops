# Question 1
marks=[78, 45, 92, 33, 67, 88]
passed=0
for i in marks:
    if i >= 40:
        print(i, ":Pass")
        passed += 1
    else:
        print("", i, ":Fail")
print("Passed:" , passed)