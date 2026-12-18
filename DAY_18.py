students = {
    "Arun": {"math": 85, "science": 90, "english": 78},
    "Bala": {"math": 45, "science": 65, "english": 55},
    "Charan": {"math": 92, "science": 88, "english": 95},
    "David": {"math": 60, "science": 72, "english": 68}
}

# Task 1: Filter students with Math marks >= 60
new = {
    key: value
    for key, value in students.items()
    if value["math"] >= 60
}
print(new)

# Task 2: Calculate average marks
averages = {
    key: (value["math"] + value["science"] + value["english"]) / 3
    for key, value in students.items()
}
print(averages)

# Task 3: Subjects with marks > 80
result = {
    student: {
        key: value
        for key, value in subjects.items()
        if value > 80
    }
    for student, subjects in students.items()
}
print(result)


# Challenge 2: Employee management
employees = {
    "Arun": {"salary": 30000, "experience": 2, "active": True},
    "Bala": {"salary": 45000, "experience": 4, "active": False},
    "Charan": {"salary": 60000, "experience": 6, "active": True},
    "David": {"salary": 25000, "experience": 1, "active": True},
    "Ethan": {"salary": 80000, "experience": 8, "active": False}
}

# Task 1: Active employees
active = {
    key: value
    for key, value in employees.items()
    if value["active"] == True
}
print(active)

# Task 2: 15% salary increment
new = {
    key: value["salary"] * 1.15
    for key, value in active.items()
}
print(new)

# Task 3: Experience >= 4 and salary > 40000
result = {
    key: value
    for key, value in employees.items()
    if value["experience"] >= 4 and value["salary"] > 40000
}
print(result)