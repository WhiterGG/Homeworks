a = int(input())
b = int(input())

even_sum = 0
odd_sum = 0
nine_sum = 0

even_count = 0
odd_count = 0
nine_count = 0

for i in range(min(a, b), max(a, b) + 1):
    if i % 2 == 0:
        even_sum += i
        even_count += 1
    else:
        odd_sum += i
        odd_count += 1

    if i % 9 == 0:
        nine_sum += i
        nine_count += 1

print(even_sum)
print(odd_sum)
print(nine_sum)

if even_count > 0:
    print(even_sum / even_count)

if odd_count > 0:
    print(odd_sum / odd_count)

if nine_count > 0:
    print(nine_sum / nine_count)

a = int(input())
b = input()

for i in range(a):
    print(b)

while True:
    num = int(input())

    if num == 7:
        print("Good bye!")
        break
    elif num > 0:
        print("Number is positive")
    elif num < 0:
        print("Number is negative")
    else:
        print("Number is equal to zero")

total = 0
maximum = None
minimum = None

while True:
    num = int(input())

    if num == 7:
        print("Good bye!")
        break

    total += num

    if maximum is None or num > maximum:
        maximum = num

    if minimum is None or num < minimum:
        minimum = num

print(total)

if maximum is not None:
    print(maximum)
    print(minimum)