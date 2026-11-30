
# DAY 1 - PYTHON RESET

# Exercise 1: Name and Age
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Hello, {name}!")
print(f"You are {age} years old.")


# Exercise 2: Addition
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
total = num1 + num2
print(f"Sum = {total}")


# Exercise 3: Simple Calculator
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

total = num1 + num2
difference = num1 - num2
product = num1 * num2
quotient = num1 / num2

print(f"Addition = {total}")
print(f"Subtraction = {difference}")
print(f"Multiplication = {product}")
print(f"Division = {quotient}")


# Exercise 4: Multiplication Table
num = int(input("Enter a number: "))

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
