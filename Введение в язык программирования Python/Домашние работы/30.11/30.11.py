numbers = [12, -5, 8, -3, 15, 6, -9, 4, 0, 21]

def mins(num):
    return num.index(min(num))

print(mins(numbers))

numbers = input("Введите числа через пробел: ")

def sort_numbers(num):
    num = num.split()
    result = []

    for i in num:
        result.append(int(i))

    result.sort()

    text = []

    for i in result:
        text.append(str(i))

    return " ".join(text)

print(sort_numbers(numbers))