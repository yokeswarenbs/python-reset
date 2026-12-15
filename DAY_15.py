
# Dictionary Comprehensions

students = {
    "Arun": 85,
    "Bala": 42,
    "Charan": 91,
    "David": 65,
    "Ethan": 35,
    "Frank": 78
}

# Task 1: Filter students with marks >= 60
result = {
    key: value
    for key, value in students.items()
    if value >= 60
}
print(result)


# Task 2: Convert marks into grades
result = {
    key: "A" if value >= 90 else
         "B" if value >= 75 else
         "C" if value >= 50 else
         "Fail"
    for key, value in students.items()
}
print(result)


# Task 3: Calculate percentage of passed students
result = {
    key: round(mark / 150 * 100, 2)
    for key, mark in students.items()
    if mark >= 50
}
print(result)
