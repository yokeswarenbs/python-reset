
# Day 10 - Python
# Topic: Functions

# 1. Calculate Square
def calculate_square(num):
    return num ** 2

print(calculate_square(5))


# 2. Calculate Total with Default Argument
def calculate_total(a, b=10):
    return a + b

print(calculate_total(20))
print(calculate_total(20, 30))


# 3. Analyze Numbers
def analyze_numbers(numbers):
    maximum = max(numbers)
    minimum = min(numbers)
    total = sum(numbers)
    average = total / len(numbers)

    return maximum, minimum, total, average

print(analyze_numbers([10, 20, 30, 40, 50]))


# 4. Count Vowels
def count_vowels(text):
    vowels = {'a', 'e', 'i', 'o', 'u'}
    count = 0

    for letter in text:
        if letter.lower() in vowels:
            count += 1

    return count

print(count_vowels("Hello World"))


# 5. Count Words
def count_words(sentence):
    return len(sentence.split())

print(count_words("Python is fun to learn"))
