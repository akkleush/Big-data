from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27018/")
db = client["practice14"]

products = db["products"]
employees = db["employees"]

products.update_one(
    {"name": "Ноутбук"},
    {"$set": {"price": 55000}}
)

employees.update_one(
    {"surname": "Пятин"},
    {"$inc": {"experience": 1}}
)

employees.update_many(
    {"job": "Программист"},
    {"$set": {"languages": ["Python", "JavaScript"]}}
)

products.update_many(
    {"name": {"$in": ["Ноутбук", "Телефон"]}},
    {"$set": {"warranty": 12}}
)

print("Товары после изменения")
for item in products.find({}, {"_id": 0}):
    print(item)

print("Сотрудники после изменения")
for item in employees.find({}, {"_id": 0}):
    print(item)

client.close()