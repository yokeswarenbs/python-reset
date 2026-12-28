
# Day 25 - Set Operations

# 1. Union
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a | b)


# 2. Intersection
print(a & b)


# 3. Difference
print(a - b)


# 4. Symmetric Difference
print(a ^ b)


# 5. Subset
print({1, 2}.issubset(a))


# 6. Superset
print(a.issuperset({1, 2}))


# 7. Removing duplicates using sets
numbers = [1, 2, 2, 3, 4, 4, 5]

unique = set(numbers)

print(unique)


# 8. Set comprehension
squares = {x ** 2 for x in range(1, 6)}

print(squares)


# 9. Dictionary values and items
student = {
    "name": "Arun",
    "age": 20,
    "marks": 85
}

print(student.values())
print(student.items())


# 10. Customer product analysis
customer_a = {
    "Laptop", "Mouse", "Keyboard",
    "Monitor", "Mouse", "Headphones"
}

customer_b = {
    "Mouse", "Keyboard", "Webcam",
    "Laptop", "Speaker"
}

print(customer_a & customer_b)
print(customer_a - customer_b)
print(customer_a | customer_b)
print(customer_a ^ customer_b)
print(customer_b.issubset(customer_a))
