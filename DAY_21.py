
# Task 1: Filter nested dictionary

employees = {
    "Arun": {"department": "IT", "salary": 45000, "rating": 8},
    "Bala": {"department": "HR", "salary": 30000, "rating": 6},
    "Charan": {"department": "IT", "salary": 60000, "rating": 9},
    "David": {"department": "Sales", "salary": 35000, "rating": 7},
    "Ethan": {"department": "IT", "salary": 25000, "rating": 5}
}

result = {
    key: value
    for key, value in employees.items()
    if value["department"] == "IT" and value["salary"] > 30000
}

print(result)


# Task 2: Department-wise average salary

groups = {}

for key, value in employees.items():
    department = value["department"]
    salary = value["salary"]

    if department not in groups:
        groups[department] = []

    groups[department].append(salary)

average = {}

for key, value in groups.items():
    avg = sum(value) / len(value)
    average[key] = avg

print(average)


# Task 3: Department-wise average rating

groups = {}

for key, value in employees.items():
    department = value["department"]
    rating = value["rating"]

    if department not in groups:
        groups[department] = []

    groups[department].append(rating)

average = {}

for key, value in groups.items():
    avg = sum(value) / len(value)
    average[key] = avg

print(average)
