
# DAY 06 - Dictionary Operations and Frequency Counting

# 1. Dictionary creation and operations

fruits = {
    "apple": 10,
    "banana": 20,
    "orange": 50,
    "watermelon": 100,
    "muskmelon": 70
}

print(fruits)
print(fruits.keys())
print(fruits.values())

fruits["banana"] = 25
fruits["grapes"] = 80

print(fruits)


# 2. Number frequency counting

numbers = [4, 5, 4, 6, 5, 4, 7, 6, 4]

frequency = {}

for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1

print(frequency)


# 3. Finding the most frequent number

max_out = 0
most_frequent = 0

for key, values in frequency.items():
    if values > max_out:
        most_frequent = key
        max_out = values

print(f"Most frequent: {most_frequent}")
print(f"Frequency: {max_out}")


# 4. Character frequency counting

word = "programming"

frequency = {}

for char in word:
    if char in frequency:
        frequency[char] += 1
    else:
        frequency[char] = 1

print(frequency)
