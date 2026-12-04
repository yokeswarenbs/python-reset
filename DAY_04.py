# DAY 4 - NESTED LOOPS AND PATTERNS

# 1. Square Pattern
for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()


# 2. Increasing Number Triangle
for i in range(1, 6):
    num = 1
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()


# 3. Inverted Number Triangle
for i in range(5, 0, -1):
    num = 1
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()


# 4. Pyramid Pattern
rows = 5

for i in range(1, rows + 1):
    for j in range(1, 2 * rows):
        if rows - i + 1 <= j <= rows + i - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


# 5. Diamond Pattern
rows = 5

for i in range(1, 2 * rows):
    width = min(i, 2 * rows - i)

    for j in range(1, 2 * rows):
        if rows - width + 1 <= j <= rows + width - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()