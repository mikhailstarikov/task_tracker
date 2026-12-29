import pandas as pd
import sqlite3


# Выгрузка данных в Excel


def export_to_excel():
    """Экспорт всех задач в файл report.xlsx"""
    conn = sqlite3.connect("tasks.db")
    df = pd.read_sql_query("SELECT * FROM tasks", conn)
    conn.close()

    df.to_excel("report.xlsx", index=False, engine="openpyxl")
    print("Отчёт успешно сохранён в report.xlsx")
