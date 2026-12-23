employees = {
    "E1": {"name": "Arun", "department": "IT", "salary": 40000, "rating": 9},
    "E2": {"name": "Bala", "department": "HR", "salary": 30000, "rating": 7},
    "E3": {"name": "Charan", "department": "IT", "salary": 50000, "rating": 8},
    "E4": {"name": "David", "department": "HR", "salary": 45000, "rating": 9},
    "E5": {"name": "Ethan", "department": "IT", "salary": 35000, "rating": 6}
}

# Challenge 1: Filter employees
result = {
    key: value
    for key, value in employees.items()
    if value["salary"] > 30000 and value["rating"] >= 8
}
print(result)


# Challenge 2: Group salaries by department
departments = {}

for employee in employees.values():
    department = employee["department"]
    salary = employee["salary"]

    if department not in departments:
        departments[department] = []

    departments[department].append(salary)

totals = {
    department: sum(salaries)
    for department, salaries in departments.items()
}
print(totals)


# Challenge 3: Average salary of employees rated 8 or above
groups = {}

for employee in employees.values():
    if employee["rating"] >= 8:
        department = employee["department"]

        if department not in groups:
            groups[department] = []

        groups[department].append(employee["salary"])

averages = {
    department: sum(salaries) / len(salaries)
    for department, salaries in groups.items()
}
print(averages)