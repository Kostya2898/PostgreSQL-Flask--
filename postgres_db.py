import psycopg2

conn = psycopg2.connect(
    dbname="tickets_postgres",
    user="postgres",
    password="your_password",
    host="localhost",
    port="5432"
)

cursor = conn.cursor()

cursor.execute("""CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100)
)""")

cursor.execute("""CREATE TABLE events (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100),
    date DATE
)""")

cursor.execute("""CREATE TABLE tickets (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    event_id INTEGER REFERENCES events(id),
    price INTEGER
)""")

cursor.executemany("INSERT INTO users (name, email) VALUES (%s, %s)", [
    ("Іван Петренко", "ivan@gmail.com"),
    ("Олена Коваль", "olena@gmail.com"),
    ("Максим Бондар", "max@gmail.com")
])

cursor.executemany("INSERT INTO events (title, date) VALUES (%s, %s)", [
    ("Концерт", "2026-05-01"),
    ("Фестиваль", "2026-06-10"),
    ("Театр", "2026-07-15")
])

cursor.executemany("INSERT INTO tickets (user_id, event_id, price) VALUES (%s, %s, %s)", [
    (1, 1, 600),
    (2, 1, 700),
    (3, 1, 800),
    (1, 1, 550),
    (2, 1, 620),
    (3, 1, 900),
    (1, 2, 400),
    (2, 2, 450),
    (3, 3, 1000)
])

print("Всі квитки з назвою заходу та користувачем:")
cursor.execute("""
SELECT tickets.id, users.name, events.title, tickets.price
FROM tickets
JOIN users ON tickets.user_id = users.id
JOIN events ON tickets.event_id = events.id
""")
print(cursor.fetchall())

print("Заходи, де продано більше 5 квитків:")
cursor.execute("""
SELECT events.title, COUNT(tickets.id) as total
FROM tickets
JOIN events ON tickets.event_id = events.id
GROUP BY events.id
HAVING COUNT(tickets.id) > 5
""")
print(cursor.fetchall())

print("Користувачі, які купили квитки дорожче 500 грн:")
cursor.execute("""
SELECT DISTINCT users.name
FROM tickets
JOIN users ON tickets.user_id = users.id
WHERE tickets.price > 500
""")
print(cursor.fetchall())

conn.commit()
conn.close()