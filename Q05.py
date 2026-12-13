# Question 5
students = {"Ali": 85, "Sara": 92, "Ahmed": 76, "Hina": 58, "Bilal": 64}

total = 0

for name, marks in students.items():
    if marks >= 80:
        grade = "A"
    elif marks >= 70:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    else:
        grade = "F"

    print(name, "-", marks, "-", grade)
    total += marks

average = total / len(students)
print("Class average:", average)