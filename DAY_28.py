# Day 28 - Python File Handling

# 1. File Modes
# r = Read
# w = Write
# a = Append
# x = Create


# 2. Writing to a file
with open("students.txt", "w") as file:
    file.write("Chinna\n")
    file.write("Rahul\n")


# 3. Appending to a file
with open("students.txt", "a") as file:
    file.write("Arun\n")


# 4. Reading entire file
with open("students.txt", "r") as file:
    print(file.read())


# 5. Reading one line
with open("students.txt", "r") as file:
    print(file.readline())


# 6. Reading all lines
with open("students.txt", "r") as file:
    print(file.readlines())


# 7. FileNotFoundError
# Opening a nonexistent file in "r" mode raises FileNotFoundError.