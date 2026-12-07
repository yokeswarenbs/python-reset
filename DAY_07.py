
# DAY 07 - PYTHON
# Topic: Functions and Arguments

# 1. Basic Function
def greet():
    print("Hello, Chinna!")

greet()


# 2. Parameters and Return
def add(a, b):
    return a + b

result = add(10, 20)
print(result)


# 3. Default Parameters
def introduce(name, country="India"):
    print(name, country)

introduce("Chinna")
introduce("Chinna", "Japan")


# 4. Keyword Arguments
def student(name, subject):
    print(name, subject)

student(subject="Python", name="Chinna")


# 5. *args - Multiple Positional Arguments
def calculate_total(*numbers):
    return sum(numbers)

print(calculate_total(10, 20, 30, 40))


# 6. **kwargs - Multiple Keyword Arguments
def display_details(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

display_details(
    name="Chinna",
    subject="Python",
    level="Beginner"
)


# 7. Combining Parameters and **kwargs
def calculate_operations(a, b, **kwargs):
    for key, value in kwargs.items():
        print(key, value)

    return a + b

result = calculate_operations(
    10, 20,
    name="Chinna",
    subject="Python"
)

print(result)
