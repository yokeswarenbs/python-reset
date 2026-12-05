
# PYTHON DAY 05 - NESTED LOOPS & LOOP CONTROL

# 1. Increasing Triangle

for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()


# 2. Inverted Triangle

for i in range(5, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()


# 3. Right-Aligned Triangle

for i in range(1, 6):
    for j in range(5 - i):
        print(" ", end=" ")
    for k in range(i):
        print("*", end=" ")
    print()


# 4. Diamond Pattern

for i in range(1, 6):
    for j in range(5 - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()

for i in range(4, 0, -1):
    for j in range(5 - i):
        print(" ", end="")
    for k in range(2 * i - 1):
        print("*", end="")
    print()


# 5. Break

for i in range(1, 21):
    if i == 12:
        break
    print(i)


# 6. Continue (Print Odd Numbers)

for i in range(1, 21):
    if i % 2 == 0:
        continue
    print(i)


# 7. Pass

for i in range(1, 11):
    if i == 5:
        pass
    print(i)


# 8. Combined Challenge

for i in range(1, 31):
    if i % 3 == 0:
        continue
    if i == 20:
        break
    print(i)
