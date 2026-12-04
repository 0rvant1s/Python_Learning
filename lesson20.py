import json

try:
    with open("tasks.json", "r", encoding="utf-8") as file:
        tasks = json.load(file)

except FileNotFoundError:
    tasks = []

except json.JSONDecodeError:
    tasks = []
    print("Файл повреждён. Создан пустой список задач")

while True:
    print("\n===== МЕНЕДЖЕР ЗАДАЧ =====")
    print("1. Добавить задачу")
    print("2. Показать задачи")
    print("3. Найти задачу")
    print("4. Удалить задачу")
    print("0. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        task = input("Введи название задачи: ")

        if task.strip() == "":
            print("Название задачи не может быть пустым!")
        else:
            tasks.append(task)
            print("Задача успешно добавлена!")

    elif choice == "2":
        if len(tasks) == 0:
            print("Список задач пуст!")
        else:
            print("\nТвои задачи: ")

            for number, task in enumerate(tasks, start=1):
                print(number, "-", task)

    elif choice == "3":
        search = input("Введи название задачи: ")
        found = False

        for task in tasks:
            if search.lower() in task.lower():
                print("Найдена задача: ", task)
                found = True

        if not found:
            print("Задача не найдена!")

    elif choice == "4":
        delete_task = input("Введи навзание задачи для удаления: ")
        found = False

        for task in tasks:
            if task.lower() == delete_task.lower():
                tasks.remove(task)
                print("Задача успешно удалена!")
                found = True
                break

        if not found:
            print("Задача не найдена!")

    elif choice == "0":
            with open("tasks.json", "w", encoding="utf-8") as file:
                    json.dump(tasks, file, ensure_ascii=False, indent=4)

            print("Задачи сохранены")
            print("Программа завершена")
            break

    else:
        print("Неверный выбор!")