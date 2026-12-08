
# DAY 08 - PYTHON

# 1. Local and Global Scope
x = 100

def show_number():
    x = 50
    print("Local:", x)

show_number()
print("Global:", x)


# 2. Global Keyword
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print("Count:", count)


# 3. Lambda Function
square = lambda n: n * n
print("Square:", square(5))

add = lambda a, b: a + b
print("Sum:", add(10, 20))


# 4. Recursive Countdown
def countdown(n):
    if n == 0:
        print("Done!")
        return
    print(n)
    countdown(n - 1)

countdown(5)


# 5. Recursive Sum
def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)

print("Recursive Sum:", recursive_sum(5))


# 6. Recursive Power
def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

print("Power:", power(2, 4))


# 7. Reverse String Using Recursion
def reverse_string(word):
    if len(word) == 0:
        return word
    return reverse_string(word[1:]) + word[0]

print("Reverse:", reverse_string("python"))


# 8. Recursive Palindrome
def is_palindrome(word):
    if len(word) <= 1:
        return True
    if word[0] != word[-1]:
        return False
    return is_palindrome(word[1:-1])

print("Palindrome:", is_palindrome("madam"))
