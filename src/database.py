import sqlite3


# Работа с SQLite
# Создание таблицы, добавление задач, получение списка и обновление статуса


def create_table():
    """Создание таблицы задач в БД"""
    conn = sqlite3.connect("tasks.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            priority INTEGER NOT NULL,
            status TEXT NOT NULL
        )""")
    conn.commit()
    conn.close()


def add_task(name, priority, status="pending"):
    """Добавление новой задачи в БД"""
    conn = sqlite3.connect("tasks.db")
    c = conn.cursor()
    c.execute(
        "INSERT INTO tasks (name, priority, status) VALUES (?, ?, ?)",
        (name, priority, status),
    )
    conn.commit()
    conn.close()


def get_tasks():
    """Получение списка всех задач"""
    conn = sqlite3.connect("tasks.db")
    c = conn.cursor()
    c.execute("SELECT * FROM tasks")
    tasks = c.fetchall()
    conn.close()
    return tasks


def update_status(task_id):
    """Маркировка задачи как выполненной"""
    conn = sqlite3.connect("tasks.db")
    c = conn.cursor()
    c.execute("UPDATE tasks SET status = 'completed' WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()


create_table()
