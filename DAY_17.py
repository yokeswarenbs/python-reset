
# Challenge 1: Student Performance Analysis

students = {
    "Arun": [85, 90, 78],
    "Bala": [60, 75, 80],
    "Charan": [95, 92, 98],
    "David": [45, 55, 65],
    "Ethan": [88, 84, 91]
}

average = {
    key: sum(value) / len(value)
    for key, value in students.items()
}

result = {
    key: {
        "Average": value,
        "Grade": "A" if value >= 90 else
                 "B" if value >= 80 else
                 "C" if value >= 60 else
                 "Fail"
    }
    for key, value in average.items()
}

print(result)


# Challenge 2: Product Inventory

products = {
    "Laptop": {"price": 50000, "stock": 5},
    "Mouse": {"price": 500, "stock": 20},
    "Keyboard": {"price": 1500, "stock": 0},
    "Monitor": {"price": 12000, "stock": 8},
    "Headphones": {"price": 2000, "stock": 3}
}

result = {
    key: {
        "Total value": value["price"] * value["stock"],
        "Availability": "Out of stock" if value["stock"] == 0 else
                        "Low stock" if value["stock"] < 5 else
                        "Available"
    }
    for key, value in products.items()
}

print(result)


# Challenge 3: Employee Salary Analysis

employees = {
    "Arun": {"salary": 30000, "experience": 2},
    "Bala": {"salary": 55000, "experience": 5},
    "Charan": {"salary": 80000, "experience": 8},
    "David": {"salary": 25000, "experience": 1},
    "Ethan": {"salary": 65000, "experience": 6}
}

result = {
    key: {
        "Annual salary": value["salary"] * 12,
        "Level": "Senior" if value["experience"] >= 7 else
                 "Mid-Level" if value["experience"] >= 4 else
                 "Junior"
    }
    for key, value in employees.items()
}

from pprint import pprint
pprint(result)
