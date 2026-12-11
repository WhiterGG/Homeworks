def text2():
    print("“Don't let the noise of others' opinions\ndrown out your own inner voice.”\n\t\t\t\tSteve Jobs")

text2()

n8 = int(input("Введите 1 число: "))
n9 = int(input("Введите 2 число: "))

def odd(a, b):
    for i in range(min(a, b) + 1, max(a, b)):
        if i % 2 != 0:
            print(i)

odd(n8, n9)

line_type = int(input("Тип линии 1 или 2: "))
line_len = int(input("Длина линии: "))
line_sign = input("Символ линии: ")

def line(direction, length, sign):
    if direction == 1:
        for i in range(1, length + 1):
            print(sign)
    elif direction == 2:
        print(length * sign)

line(line_type, line_len, line_sign)

def maxnums(a, b, c, d):
    return max(a, b, c, d)

result = maxnums(1, 2, 3, 4)
print(result)

n3 = int(input("Введите 1 число: "))
n4 = int(input("Введите 2 число: "))

def summa(a, b):
    total = 0

    for i in range(min(a, b), max(a, b) + 1):
        total += i
    return total

result = summa(n3, n4)
print(result)

number = int(input("Введите число: "))

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True

print(is_prime(number))

number = int(input("Введите шестизначное число: "))

def lucky(num):
    num = str(num)

    if len(num) != 6 or not num.isdigit():
        return False

    first = int(num[0]) + int(num[1]) + int(num[2])
    second = int(num[3]) + int(num[4]) + int(num[5])

    if first == second:
        return True
    else:
        return False

print(lucky(number))