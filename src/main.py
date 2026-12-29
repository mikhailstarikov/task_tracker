import sqlite3
from database import create_table, add_task, get_tasks, update_status
from excel_export import export_to_excel

# Основное меню
while True:
    print("\nМеню:")
    print("1. Добавить задачу")
    print("2. Просмотреть задачи")
    print("3. Отметить задачу как выполненную")
    print("4. Экспортировать отчёт в Excel")
    print("5. Выйти")
    choice = input("Выберите опцию: ")

    if choice == '1':
        name = input("Введите название задачи: ")
        priority = int(input("Введите приоритет (1-5): "))
        add_task(name, priority)
        print("Задача добавлена!")
    elif choice == '2':
        tasks = get_tasks()
        if not tasks:
            print("Задач ещё нет.")
        else:
            print("\nСписок задач:")
            for task in tasks:
                print(f"ID: {task[0]}, Название: {task[1]}, Приоритет: {task[2]}, Статус: {task[3]}")
    elif choice == '3':
        task_id = int(input("Введите ID задачи: "))
        update_status(task_id)
        print("Статус изменён!")
    elif choice == '4':
        export_to_excel()
    elif choice == '5':
        break
    else:
        print("Неверный выбор. Попробуйте снова.")