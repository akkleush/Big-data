from pymongo import MongoClient
from random import choice, randint, random

client = MongoClient("mongodb://localhost:27018/")
db = client["practice14"]

products = db["products"]
employees = db["employees"]

names = ["Ноутбук", "Телефон", "Монитор", "Мышь", "Клавиатура"]
brands = ["Samsung", "Asus", "Xiaomi", "Logitech"]

goods = []

for name in names:
    product = {
        "name": name,
        "brand": choice(brands),
        "price": randint(2000, 90000),
        "in_stock": random() > 0.3
    }
    goods.append(product)

students = [
    ("Владислав", "Пятин"),
    ("Фёдор", "Сучков"),
    ("Николай", "Скворцов"),
    ("Александр", "Неженцев"),
    ("Артём", "Попов"),
    ("Дмитрий", "Петров"),
    ("Максим", "Кузнецов"),
    ("Илья", "Смирнов")
]

jobs = ["Программист", "Продавец", "Консультант", "Кассир"]

workers = []

for name, surname in students:
    employee = {
        "name": name,
        "surname": surname,
        "age": randint(19, 22),
        "experience": randint(0, 2),
        "job": choice(jobs)
    }
    workers.append(employee)

products.insert_many(goods)
employees.insert_many(workers)

print("Товары")
for item in products.find({}, {"_id": 0}):
    print(item)

print("Сотрудники")
for item in employees.find({}, {"_id": 0}):
    print(item)

client.close()