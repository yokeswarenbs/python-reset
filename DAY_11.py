
# Day 11 - Python Practice

# 1. Number Classification
num = 12

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

if num != 0:
    if num % 2 == 0:
        print("Even")
    else:
        print("Odd")


# 2. Largest of Three Numbers
a, b, c = 10, 25, 15

if a == b == c:
    print("All numbers are equal")
elif a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# 3. FizzBuzz
for i in range(1, 21):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


# 4. Increasing Star Pattern
num = 5

for i in range(1, num + 1):
    for j in range(i):
        print("*", end="")
    print()


# 5. Decreasing Star Pattern
num = 5

for i in range(num):
    for j in range(i, num):
        print("*", end="")
    print()


# 6. Number Pyramid
num = 5

for i in range(1, num + 1):
    for j in range(i, num):
        print(" ", end="")
    for j in range(1, i + 1):
        print(j, end="")
    for j in range(i - 1, 0, -1):
        print(j, end="")
    print()


# 7. List Analysis
numbers = [12, 7, 25, 8, 13]

total = 0
largest = numbers[0]
smallest = numbers[0]
even = 0
odd = 0

for num in numbers:
    total += num

    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Largest:", largest)
print("Smallest:", smallest)
print("Sum:", total)
print("Even count:", even)
print("Odd count:", odd)
