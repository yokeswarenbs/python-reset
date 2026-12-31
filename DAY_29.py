# Day 29 - Exception Handling

# 1. try and except
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a / b)
except ValueError:
    print("Enter valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")


# 2. try, except and else
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
except ValueError:
    print("Enter valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(result)


# 3. try, except, else and finally
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
except ValueError:
    print("Enter valid number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print(result)
finally:
    print("Calculation completed")


# 4. Raising exceptions
def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("Invalid amount")
    if amount > balance:
        raise ValueError("Insufficient balance")
    return balance - amount


print(withdraw(5000, 2000))


# 5. Final challenge
def divide(a, b):
    try:
        if a < 0 or b < 0:
            raise ValueError("Negative number")

        result = a / b

    except ValueError as e:
        print(e)

    except ZeroDivisionError:
        print("Cannot divide by zero")

    else:
        print(result)

    finally:
        print("Program executed")


divide(10, 2)