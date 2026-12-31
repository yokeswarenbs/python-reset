
# Day 30 - Iterators and Generators

# 1. Basic Iterator
numbers = [10, 20, 30, 40, 50]
new = iter(numbers)

print(next(new))
print(next(new))
print(next(new))


# 2. Custom Countdown Iterator
class Countdown:
    def __init__(self, limit):
        self.current = limit
        self.limit = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            value = self.current
            self.current -= 1
            return value
        raise StopIteration


num = Countdown(5)

for value in num:
    print(value)


# 3. Generator using yield
def countdown(n):
    for i in range(n, 0, -1):
        yield i


for num in countdown(5):
    print(num)


# 4. Generator Expression
squares = (x ** 3 for x in range(1, 6))

for num in squares:
    print(num)
