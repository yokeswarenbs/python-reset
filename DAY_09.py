
# DAY 09 - Python Comprehensions

# 1. List Comprehension

numbers = [1, 2, 3, 4, 5, 6]

# Generate squares
squares = [num ** 2 for num in numbers]
print("Squares:", squares)

# Filter even numbers
even_numbers = [num for num in numbers if num % 2 == 0]
print("Even Numbers:", even_numbers)


# 2. Set Comprehension

values = [1, 2, 2, 3, 3, 4, 5]

unique_squares = {num ** 2 for num in values}
print("Unique Squares:", unique_squares)


# 3. Dictionary Comprehension

marks = {
    "Alice": 85,
    "Bob": 45,
    "Charlie": 72,
    "David": 55
}

# Filter students who scored at least 60
passed_students = {
    name: score
    for name, score in marks.items()
    if score >= 60
}

print("Passed Students:", passed_students)


# Transform dictionary values
scaled_marks = {
    name: score / 10
    for name, score in marks.items()
}

print("Scaled Marks:", scaled_marks)
