
# 1. Second Largest Distinct Number
nums = [10, 5, 20, 20, 8]

largest = float('-inf')
second_largest = float('-inf')

for num in nums:
    if num > largest:
        second_largest = largest
        largest = num
    elif num < largest and num > second_largest:
        second_largest = num

print(second_largest)


# 2. Find Missing Number
nums = [1, 2, 3, 5, 6]

n = len(nums) + 1
expected_sum = n * (n + 1) // 2
actual_sum = 0

for num in nums:
    actual_sum += num

print(expected_sum - actual_sum)


# 3. First Non-Repeating Character
word = "aabbcdeef"
count = {}

for char in word:
    if char in count:
        count[char] += 1
    else:
        count[char] = 1

for char, frequency in count.items():
    if frequency == 1:
        print(char)
        break


# 4. Find Duplicate Elements
nums = [1, 2, 3, 2, 4, 5, 1, 6, 3]
count = {}

for num in nums:
    if num in count:
        count[num] += 1
    else:
        count[num] = 1

for num, frequency in count.items():
    if frequency > 1:
        print(num)


# 5. Longest Consecutive 1s
nums = [1, 1, 0, 1, 1, 1, 0, 1, 1]

current = 0
max_count = 0

for num in nums:
    if num == 1:
        current += 1
        if current > max_count:
            max_count = current
    else:
        current = 0

print(max_count)
