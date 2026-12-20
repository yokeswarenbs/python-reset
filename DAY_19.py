
# DAY 19 - PYTHON

# TASK 1: Student Average Analysis

students = {
    "Arun": {"math": 85, "science": 90, "english": 78},
    "Bala": {"math": 65, "science": 72, "english": 80},
    "Charan": {"math": 95, "science": 88, "english": 92}
}

# Calculate averages
average = {
    key: (value["math"] + value["science"] + value["english"]) / 3
    for key, value in students.items()
}

print("Student Averages:", average)

# Filter students scoring above 80
new = {
    key: value
    for key, value in average.items()
    if value > 80
}

print("Above 80:", new)

# Find highest average
highest = max(average.values())

result = {
    key
    for key, value in average.items()
    if value == highest
}

print("Highest Average Student:", result)


# TASK 2: Employee Salary Analysis

employees = {
    "Arun": {"salary": 30000, "experience": 2},
    "Bala": {"salary": 45000, "experience": 4},
    "Charan": {"salary": 60000, "experience": 6},
    "David": {"salary": 25000, "experience": 1},
    "Eshan": {"salary": 55000, "experience": 5}
}

# Create name-salary dictionary
salary = {
    name: details["salary"]
    for name, details in employees.items()
}

print("\nEmployee Salaries:", salary)

# Employees earning above 40000
high_salary = {
    name: details["salary"]
    for name, details in employees.items()
    if details["salary"] > 40000
}

print("Above 40000:", high_salary)

# Employees with experience above 3 years
experienced = {
    name: details["experience"]
    for name, details in employees.items()
    if details["experience"] > 3
}

print("Experienced Employees:", experienced)

# Highest salary employee
highest_salary = max(salary.values())

highest_employee = {
    name: value
    for name, value in salary.items()
    if value == highest_salary
}

print("Highest Salary:", highest_employee)

# Average salary
average_salary = sum(salary.values()) / len(salary)

print("Average Salary:", average_salary)
