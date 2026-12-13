# Question 9
students = [
    {"name": "Ali",   "marks": [80, 75, 90]},
    {"name": "Sara",  "marks": [95, 88, 92]},
    {"name": "Ahmed", "marks": [55, 62, 48]},
]

topper_name = None
topper_avg = 0

for student in students:
    name = student["name"]
    marks = student["marks"]
    average = sum(marks) / len(marks)

    if average >= 60:
        status = "Pass"
    else:
        status = "Fail"

    print(f"{name}: {average:.2f} - {status}")

    if average > topper_avg:
        topper_avg = average
        topper_name = name

print(f"Topper: {topper_name} ({topper_avg:.2f})")