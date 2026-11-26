print("Задача 1")

try:
    number = int(input("Введите целое число: "))

    print(number ** 2)

except ValueError:
    print("Введите целое число!")

print("Задача 2")

try:
    num1 = int(input("Введите целое число: "))
    num2 = int(input("Введите целое число: "))

    print(num1 / num2)

except ValueError:
    print("Нужно ввести два целых числа!")
except ZeroDivisionError:
    print("На ноль делить нельзя!")

print("Задача 3")

days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

try:
    day = int(input("Введите целое число: "))
    
    if day < 1 or day > 7:
        raise IndexError
    
    print(days[day - 1])
    
except ValueError:
    print("Введите номер дня!")
except IndexError:
    print("Нет такого дня!")
finally:
    print("Проверка завершена!")