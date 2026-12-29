# Day 27 - Exception Handling

# 1. Basic try-except
try:
    num = int(input("Enter a number: "))
    print(10 / num)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Enter a valid number")


# 2. Else and Finally
try:
    num = int(input("Enter a number: "))
    result = 100 / num
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid input")
else:
    print(result)
finally:
    print("Execution completed")


# 3. Raising an exception
def check_age(age):
    if age < 0:
        raise ValueError("Age can't be negative")
    elif age >= 18:
        return "Eligible"
    else:
        return "Not Eligible"


print(check_age(15))
print(check_age(80))


# 4. Exception handling with a function
def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"


print(divide(10, 2))
print(divide(10, 0))