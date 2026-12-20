# Day 20 - Sorting and Lambda

numbers = [45, 12, 89, 23, 67]

# Ascending order
print(sorted(numbers))

# Descending order
print(sorted(numbers, reverse=True))


# Sorting dictionary items by value
sales = {
    "Laptop": 12,
    "Mobile": 25,
    "Tablet": 8,
    "Headphones": 18
}

sorted_sales = sorted(
    sales.items(),
    key=lambda item: item[1],
    reverse=True
)

print(sorted_sales)


# Sorting list of dictionaries by salary
employees = [
    {"name": "Arun", "salary": 30000},
    {"name": "Bala", "salary": 45000},
    {"name": "Charan", "salary": 25000},
    {"name": "David", "salary": 60000}
]

sorted_employees = sorted(
    employees,
    key=lambda item: item["salary"],
    reverse=True
)

for employee in sorted_employees:
    print(employee["name"], employee["salary"])