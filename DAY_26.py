# Day 26 - Python Tuples

# 1. Creating a tuple
numbers = (10, 20, 30, 40, 50)
print(numbers)

# 2. Indexing and slicing
print(numbers[0])
print(numbers[-1])
print(numbers[1:4])
print(len(numbers))

# 3. Tuple unpacking
person = ("Chinna", 21, "Student")
name, age, role = person

print(name)
print(age)
print(role)

# 4. count() and index()
values = (10, 20, 10, 30, 10, 40)
print(values.count(10))
print(values.index(30))

# 5. Tuple to list and back
colors = ("Red", "Blue", "Green")
color_list = list(colors)

color_list.append("Yellow")
colors = tuple(color_list)

print(colors)

# 6. Nested tuples and iteration
students = (
    ("Arun", 85),
    ("Bala", 92),
    ("Kumar", 78),
    ("David", 92)
)

for name, marks in students:
    print(name, marks)

# 7. Student marks challenge
highest = max(marks for name, marks in students)
count = sum(1 for name, marks in students if marks == highest)

print("Highest marks:", highest)
print("Students with highest marks:", count)

# 8. Product inventory challenge
products = (
    ("Laptop", 55000, 2),
    ("Mouse", 500, 5),
    ("Keyboard", 1500, 3),
    ("Monitor", 12000, 2)
)

total_quantity = 0
inventory_value = 0
most_expensive = products[0]

for name, price, quantity in products:
    total_quantity += quantity
    inventory_value += price * quantity

    if price > most_expensive[1]:
        most_expensive = (name, price, quantity)

print("Total quantity:", total_quantity)
print("Inventory value:", inventory_value)
print("Most expensive product:", most_expensive[0])