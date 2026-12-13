
# Day 13 - Python Practice

# 1. Find Most Frequent Element
nums = [1, 3, 2, 3, 4, 3, 2, 1]
seen = {}

for num in nums:
    if num in seen:
        seen[num] += 1
    else:
        seen[num] = 1

max1 = 0
key1 = None

for key, value in seen.items():
    if value > max1:
        max1 = value
        key1 = key

print(key1)


# 2. First Non-Repeating Element
nums = [4, 5, 1, 2, 1, 4, 5, 3]
seen = {}

for num in nums:
    if num in seen:
        seen[num] += 1
    else:
        seen[num] = 1

found = False

for key, value in seen.items():
    if value == 1:
        print(key)
        found = True
        break

if not found:
    print("None")


# 3. Group Anagrams
words = ["arc", "car", "elbow", "below"]
groups = {}

for word in words:
    signature = "".join(sorted(word))

    if signature not in groups:
        groups[signature] = []

    groups[signature].append(word)

print(groups)


# 4. Move Zeros to End
nums = [0, 1, 0, 3, 12]
j = 0

for i in range(len(nums)):
    if nums[i] != 0:
        nums[i], nums[j] = nums[j], nums[i]
        j += 1

print(nums)


# 5. Intersection Without Duplicates
nums1 = [1, 2, 2, 3, 4, 5]
nums2 = [2, 2, 3, 5, 6]
seen = {}
result = []

for num in nums1:
    if num in seen:
        seen[num] += 1
    else:
        seen[num] = 1

for key, value in seen.items():
    if key in nums2:
        result.append(key)

print(result)
