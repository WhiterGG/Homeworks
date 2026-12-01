print("Задача 1")

student = {"name": "Илья", "age": 27, "group": "Дизайнеры"}

print("Имя:",student["name"])
print("Возраст:",student["age"])
print("Группа:",student["group"])

print("Задача 2")

product = {"name": "Тетрадь", "price": 40}

product["price"] = 55
product["count"] = 3

print(product)

print("Задача 3")

words = {"cat": "кот", "dog": "собака", "book": "книга"}

print(words.get("book"))
print(words.get("sun","перевод не найден!"))

print("Задача 4")

backpack = {"тетрадь": 3, "ручка": 2, "яблоко": 1}

del(backpack["яблоко"])

if "яблоко" in backpack:
    print("True")
else:
    print("False")
    
print(len(backpack))

print("Задача 5")

prices = {"хлеб": 50, "молоко": 90, "сыр": 150}

for product, price in prices.items():
    print(product, "-", price, "руб.")