import psycopg
from pymongo import MongoClient

conn = psycopg.connect(
    dbname="mydb",
    user="myuser",
    password="mypassword",
    host="localhost",
    port=5432
)

cur = conn.cursor()

client = MongoClient("mongodb://myuser:mypassword@localhost:27017/")
db = client["mydb"]
collection = db["users"]

cur.execute("SELECT * FROM users ORDER BY id")
data = cur.fetchall()

for row in data:
    user = {
        "_id": row[0],
        "name": row[1],
        "email": row[2],
        "created_at": str(row[3])
    }
    collection.replace_one({"_id": row[0]}, user, upsert=True)

print("Данные из PostgreSQL перенесены в MongoDB")

for user in collection.find():
    print(user)

cur.execute("""
    CREATE TABLE IF NOT EXISTS users3 (
        id INTEGER PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        email VARCHAR(100) UNIQUE,
        created_at TIMESTAMP
    )
""")

for user in collection.find():
    cur.execute("""
        INSERT INTO users3 (id, name, email, created_at)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (id) DO UPDATE SET
            name = EXCLUDED.name,
            email = EXCLUDED.email,
            created_at = EXCLUDED.created_at
    """, (user["_id"], user["name"], user["email"], user["created_at"]))

conn.commit()

print("Данные из MongoDB перенесены в PostgreSQL")

cur.execute("SELECT * FROM users3 ORDER BY id")

for row in cur.fetchall():
    print(row)

cur.close()
conn.close()
client.close()