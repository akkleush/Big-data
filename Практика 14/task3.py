from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27018/")
db = client["practice14"]

products = db["products"]
employees = db["employees"]

print("Товары дороже 30000 рублей")

goods = products.find(
    {"price": {"$gt": 30000}},
    {"_id": 0, "name": 1, "price": 1}
)

for item in goods:
    print(item)

count = products.count_documents({"price": {"$gt": 30000}})

print("Количество товаров:", count)

print("Сотрудники со специальностью программист")

workers = employees.find(
    {"job": "Программист"},
    {"_id": 0, "surname": 1, "job": 1}
)

for worker in workers:
    print(worker)

client.close()