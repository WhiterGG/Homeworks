def text1():
    print("“Don't compare yourself with anyone in this world…\nif you do so, you are insulting yourself.”\n\t\t\t\t\tBill Gates")

text1()

n1 = int(input("Введите 1 число: "))
n2 = int(input("Введите 2 число: "))

def even(a, b):
    for i in range(min(a, b) + 1, max(a, b)):
        if i % 2 == 0:
            print(i)

even(n1, n2)

size = int(input("Введите размер квадрата: "))
sign = input("Введите символ: ")
filled = input("Заполнить квадрат? Да/Нет: ").lower() == "да"

def square(size, sign, filled):
    for i in range(size):
        if filled == True:
            print(sign * size)
        elif i == 0 or i == size - 1:
            print(sign * size)
        else:
            print(sign + " " * (size - 2) + sign)

square(size, sign, filled)

def minnums(a, b, c, d, e):
    return min(a, b, c, d, e)

result = minnums(8, 3, 12, 4, 9)
print(result)

n5 = int(input("Введите 1 число: "))
n6 = int(input("Введите 2 число: "))

def done(a, b):
    total = 1

    if a > b:
        a, b = b, a

    for i in range(a, b + 1):
        total *= i
    return total

result = done(n5, n6)
print(result)

n7 = int(input("Введите число: "))

def go(number):
    return len(str(abs(number)))

print(go(n7))

number = int(input("Введите число: "))

def palindrome(num):
    num = str(num)
    reverse = ""

    for i in num:
        reverse = i + reverse

    if num == reverse:
        return True
    else:
        return False

print(palindrome(number))