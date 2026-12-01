
# PYTHON DAY 02 - CONDITIONAL STATEMENTS

# Exercise 01: Positive, Negative or Zero

num = int(input("Enter your number: "))

if num > 0:
    print(f"{num} is positive")
elif num < 0:
    print(f"{num} is negative")
else:
    print(f"{num} is zero")


# Exercise 02: Even or Odd

num = int(input("Enter your number: "))

if num % 2 == 0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")


# Exercise 03: Largest of Three Numbers

num1 = int(input("Enter your first number: "))
num2 = int(input("Enter your second number: "))
num3 = int(input("Enter your third number: "))

if num1 >= num2 and num1 >= num3:
    print(f"{num1} is the largest")
elif num2 >= num1 and num2 >= num3:
    print(f"{num2} is the largest")
else:
    print(f"{num3} is the largest")


# Exercise 04: Grade Calculator

mark = int(input("Enter your mark: "))

if mark < 0 or mark > 100:
    print("Invalid mark")
elif mark >= 90:
    print("A")
elif mark >= 80:
    print("B")
elif mark >= 70:
    print("C")
elif mark >= 60:
    print("D")
else:
    print("Fail")


# Exercise 05: Login Authentication

username = "chinna"
key = "luffy123"

name = input("Enter your username: ")
password = input("Enter your password: ")

if username == name and key == password:
    print("Login successful")
else:
    print("Invalid login")
