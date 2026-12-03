# DAY 03 - PYTHON PRACTICE
# Topics: while loops, break, while-else, nested conditions, logical operators

# ==========================================
# CHALLENGE 1 - ATM WITHDRAWAL SIMULATOR
# ==========================================

balance = 10000
amount = int(input("Enter withdrawal amount: "))

if amount <= 0:
    print("Invalid Amount")
elif amount > balance:
    print("Insufficient Balance")
else:
    balance = balance - amount
    print("Remaining Balance:", balance)


# ==========================================
# CHALLENGE 2 - MULTIPLE ELIF CONDITIONS
# ==========================================

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 70:
    print("Grade C")
else:
    print("Grade F")


# ==========================================
# CHALLENGE 3 - LOGICAL OPERATORS
# ==========================================

balance = 10000
amount = int(input("Enter withdrawal amount: "))

if amount <= balance and amount > 0:
    print(balance - amount, "is deducted")
elif amount <= 0:
    print("Invalid Amount")
else:
    print("Insufficient Balance")


# ==========================================
# CHALLENGE 4 - ATM WITH LIMITED ATTEMPTS
# ==========================================

balance = 10000
i = 3

while i != 0:
    withdraw = int(input("Enter withdrawal amount: "))

    if withdraw <= 0 or withdraw > balance:
        print("Transaction Failed")
    else:
        balance = balance - withdraw
        print("Remaining Balance:", balance)

        if balance == 0:
            print("Account Empty")
            break

    i = i - 1


# ==========================================
# CHALLENGE 5 - NUMBER GUESSING GAME
# ==========================================

num = 47
i = 5

while i != 0:
    guess = int(input("Enter your guess: "))

    if guess > num:
        print("Too High!")
    elif guess < num:
        print("Too Low!")
    else:
        print("You Won!")
        break

    i = i - 1

else:
    print("The number was:", num)


# ==========================================
# CHALLENGE 6 - PASSWORD AUTHENTICATION
# ==========================================

password = "Python123"
i = 3

while i != 0:
    user = input("Enter your password: ")

    if user != password:
        print("Incorrect Password!")
    else:
        print("Login Successful!")
        break

    i = i - 1

else:
    print("Account Locked!")


# ==========================================
# CHALLENGE 7 - MENU-DRIVEN CALCULATOR
# ==========================================

while True:
    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    num = int(input("Choose an operation: "))

    if num <= 0 or num > 5:
        print("Invalid Choice!")

    elif num == 5:
        break

    else:
        A = int(input("Enter first number: "))
        B = int(input("Enter second number: "))

        if num == 1:
            print("Result:", A + B)

        elif num == 2:
            print("Result:", A - B)

        elif num == 3:
            print("Result:", A * B)

        elif num == 4:
            if B == 0:
                print("Division by Zero!")
            else:
                print("Result:", A / B)


# ==========================================
# CHALLENGE 8 - STUDENT GRADE MANAGEMENT
# ==========================================

while True:
    a = int(input("Enter first mark: "))
    b = int(input("Enter second mark: "))
    c = int(input("Enter third mark: "))

    if a < 0 or a > 100 or b < 0 or b > 100 or c < 0 or c > 100:
        print("Invalid Mark")

    elif a < 35 or b < 35 or c < 35:
        print("Failed")
        break

    else:
        total = a + b + c
        average = total / 3

        print("Total:", total)
        print("Average:", average)

        if average >= 90:
            print("Grade A")
        elif average >= 80:
            print("Grade B")
        elif average >= 70:
            print("Grade C")
        elif average >= 60:
            print("Grade D")
        else:
            print("Grade F")

        break
