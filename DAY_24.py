
# Day 24 - Python Sets

# 1. Creating a set
numbers = {1, 2, 3, 4, 5}
print(numbers)

# 2. Removing duplicates using set()
values = [1, 2, 2, 3, 3, 4]
unique_values = set(values)
print(unique_values)

# 3. Union
a = {1, 2, 3}
b = {3, 4, 5}
print(a | b)

# 4. Intersection
print(a & b)

# 5. Difference
print(a - b)

# 6. Membership
print(3 in a)
print(7 in a)

# 7. Adding elements
fruits = {"apple", "banana"}
fruits.add("orange")
print(fruits)

# 8. Removing elements
fruits.remove("banana")
fruits.discard("grapes")
print(fruits)

# 9. Unique visitors
visits = ["Alex", "John", "Alex", "Sam", "John"]
unique_visitors = set(visits)

print("Total visits:", len(visits))
print("Unique visitors:", len(unique_visitors))
