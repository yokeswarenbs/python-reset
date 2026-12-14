
# Day 14 - List Comprehensions

nums = [1, 2, 3, 4, 5]

squares = [num ** 2 for num in nums]
print(squares)

evens = [num for num in nums if num % 2 == 0]
print(evens)

labels = ["Even" if num % 2 == 0 else "Odd" for num in nums]
print(labels)

even_squares = [num ** 2 for num in nums if num % 2 == 0]
print(even_squares)


# Dictionary Comprehensions

nums = [1, 2, 3, 4]

cubes = {num: num ** 3 for num in nums}
print(cubes)

even_squares = {num: num ** 2 for num in nums if num % 2 == 0}
print(even_squares)

prices = {"Apple": 100, "Mango": 80, "Orange": 60}

updated_prices = {
    key: num + num / 10
    for key, num in prices.items()
}
print(updated_prices)


# Set Comprehensions

nums = [1, 2, 3, 4, 5]

squares = {num ** 2 for num in nums}
print(squares)

even_multiples = {num * 10 for num in nums if num % 2 == 0}
print(even_multiples)


# Mixed Dictionary Comprehension

students = {
    "Arun": 85,
    "Bala": 42,
    "Charan": 91,
    "David": 65,
    "Ethan": 35,
    "Frank": 78
}

result = {
    key: "A" if num >= 90 else "B" if num >= 75 else "C"
    for key, num in students.items()
    if num >= 60
}

print(result)
