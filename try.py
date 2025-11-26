import sqlite3

# Подключаемся к базе
conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# Создаём таблицу users
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    role TEXT DEFAULT 'user'
)
""")

# Добавляем тестового пользователя
cursor.execute("""
INSERT INTO users (username, role)
VALUES (?, ?)
""", ("alice", "admin"))

conn.commit()
conn.close()

print("Таблица создана и пользователь добавлен!")