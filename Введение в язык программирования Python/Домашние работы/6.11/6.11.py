print("Задание 1")

numbers = [12, -5, 8, -3, 15, 6, -9, 4, 0, 21]

total_minus = 0
total_even = 0
total_odd = 0
total_indexes = 1

for minus in numbers:
    if minus < 0:
        total_minus += minus
print(total_minus)

for even in numbers:
    if even % 2 == 0:
        total_even += even
print(total_even)

for odd in numbers:
    if odd % 2 != 0:
        total_odd += odd
print(total_odd)

for indexes in range(len(numbers)):
    if indexes % 3 == 0:
        total_indexes *= numbers[indexes]
print(total_indexes)

a = numbers.index(min(numbers))
b = numbers.index(max(numbers))

total = 1

for i in range(min(a, b) + 1, max(a, b)):
    total *= numbers[i]

print(total)

first = -1
last = -1

for i in range(len(numbers)):
    if numbers[i] > 0:
        if first == -1:
            first = i
        last = i

total = 0

if first != -1:
    for i in range(first + 1, last):
        total += numbers[i]

print(total)

print("Задание 2")

numbers1 = [12, -5, 8, -3, 15, 6, -9, 4, 0, 21]
numbers2 = []
numbers3 = []
numbers4 = []
numbers5 = []

print(numbers1)

for even in numbers1:
    if even % 2 == 0:
        numbers2.append(even)
print(numbers2)

for odd in numbers1:
    if odd % 2 != 0:
        numbers3.append(odd)
print(numbers3)

for minus in numbers1:
    if minus < 0:
        numbers4.append(minus)
print(numbers4)

for plus in numbers1:
    if plus > 0:
        numbers5.append(plus)
print(numbers5)