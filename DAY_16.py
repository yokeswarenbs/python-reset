
# QUESTION 1: Nested Dictionary - Average marks >= 80

students = {
    "Arun": {"math": 85, "science": 90},
    "Bala": {"math": 65, "science": 70},
    "Charan": {"math": 95, "science": 88},
    "David": {"math": 75, "science": 82},
    "Ethan": {"math": 90, "science": 75}
}

result = [
    key for key, value in students.items()
    if (value["math"] + value["science"]) / 2 >= 80
]
print(result)


# QUESTION 2: Top Two Most Frequent Elements

nums = [4, 2, 4, 3, 2, 4, 5, 2, 2, 3, 5]

seen = {}

for num in nums:
    if num in seen:
        seen[num] += 1
    else:
        seen[num] = 1

frequent = None
second_frequent = None
max_freq = 0
sec_freq = 0

for key, value in seen.items():
    if value > max_freq:
        second_frequent = frequent
        sec_freq = max_freq
        frequent = key
        max_freq = value
    elif value > sec_freq and value < max_freq:
        second_frequent = key
        sec_freq = value

print(frequent, second_frequent)


# QUESTION 3: Independent Recoding

nums = [7, 3, 7, 5, 3, 7, 2, 3, 3, 5, 2, 7, 3]

seen = {}

for num in nums:
    if num in seen:
        seen[num] += 1
    else:
        seen[num] = 1

highest = None
second = None
max_frequency = 0
sec_frequency = 0

for key, value in seen.items():
    if value > max_frequency:
        second = highest
        sec_frequency = max_frequency
        highest = key
        max_frequency = value
    elif value > sec_frequency and value < max_frequency:
        second = key
        sec_frequency = value

print(highest, second)
