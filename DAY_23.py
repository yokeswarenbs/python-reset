
# Day 23 - Python Functions and Dictionaries


# 1. Calculate Salary

def calculate_salary(employee):
    return employee["basic"] + employee["bonus"]


employee = {
    "name": "Arun",
    "basic": 20000,
    "bonus": 5000
}

print(calculate_salary(employee))


# 2. Give Bonus

def give_bonus(employee):
    employee["basic"] += 5000
    return employee


employee = {
    "name": "Arun",
    "basic": 20000,
    "bonus": 5000,
    "rating": 8
}

print(give_bonus(employee))


# 3. Get Discount

def get_discount(product):
    product["price"] = product["price"] - (
        product["price"] * product["discount"] / 100
    )
    return product


product = {
    "name": "Laptop",
    "price": 50000,
    "discount": 10
}

print(get_discount(product))


# 4. Filter Passed Students

def filter_passed(students):
    result = []

    for num in students:
        if num["marks"] >= 50:
            result.append(num)

    return result


students = [
    {"name": "Arun", "marks": 85},
    {"name": "Bala", "marks": 42},
    {"name": "Charan", "marks": 91},
    {"name": "David", "marks": 35},
    {"name": "Ethan", "marks": 76}
]

print(filter_passed(students))


# 5. Analyze Employees - Boss Challenge

def analyze_employees(employees):
    result = []
    salary = 0

    for num in employees:
        if num["rating"] >= 8:
            result.append(num["name"])
            salary += num["salary"]

    return result, salary / len(result)


employees = [
    {"name": "Arun", "salary": 30000, "rating": 8},
    {"name": "Bala", "salary": 45000, "rating": 6},
    {"name": "Charan", "salary": 25000, "rating": 9},
    {"name": "David", "salary": 60000, "rating": 7},
    {"name": "Ethan", "salary": 50000, "rating": 9}
]

print(analyze_employees(employees))
