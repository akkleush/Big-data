import psycopg
import csv

conn = psycopg.connect(
    dbname="mydb",
    user="myuser",
    password="mypassword",
    host="localhost",
    port=5432
)

cur = conn.cursor()

cur.execute("""
    CREATE TABLE IF NOT EXISTS users2 (
        id SERIAL PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        email VARCHAR(100) UNIQUE,
        created_at TIMESTAMP DEFAULT now()
    )
""")

cur.execute("""
    INSERT INTO users2 (name, email) VALUES
    ('Влад', 'vlad@example.com'),
    ('Федя', 'fedya@example.com'),
    ('Коля', 'kolya@example.com')
    ON CONFLICT (email) DO NOTHING
""")

conn.commit()

cur.execute("SELECT * FROM users2 ORDER BY id")
data = cur.fetchall()

with open("users.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["id", "name", "email", "created_at"])
    writer.writerows(data)

print("Данные сохранены в users.csv")

cur.close()
conn.close()