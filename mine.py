import json
import os

students = []

def save_students():
    file = open("students.json", "w", encoding="utf-8")

    json.dump(students, file, ensure_ascii=False, indent=4)

    file.close()
    print("Данные сохранены!")

def load_students():
    if not os.path.exists("students.json"):
        return []

    file = open("students.json", "r", encoding="utf-8")

    students = json.load(file)

    file.close()

    return students
    
students = load_students()

def show_students():
    if len(students) == 0:
        print("Список учеников пуст!")
    else:
        print("\nСписок учеников:")

        for student in students:
            print(student["name"], "-", student["score"])
            
def sort_students():
    if len(students) == 0:
        print("Список учеников пуст!")
        return
    students.sort(key=lambda student: student["score"], reverse=True)

    print("\nУченики по убыванию баллов:")

    for student in students:
        print(student["name"], "-", student["score"])
        
    save_students()

def add_student():
    name = input("Введите имя ученика: ")
    found = False

    for student in students:
        if student["name"] == name:
            found = True
            break

    if not found:
        while True:
            try:
                score = int(input("Введите балл: "))
                
                if 0 <= score <= 300:
                	break
                else:
                	print("Балл должен быть от 0 до 300!")             
                	
            except ValueError:
                print("Ошибка! Введите число.")

        student = {
            "name": name,
            "score": score
        }

        students.append(student)
        save_students()

        print("Ученик добавлен и сохранён!")

    else:
        print("Такой ученик уже существует!")
    
def show_statistics():
    if len(students) == 0:
        print("Список учеников пуст!")
    else:
        total = 0
        maximum = students[0]["score"]

        for student in students:
            total += student["score"]

            if student["score"] > maximum:
                maximum = student["score"]

        average = total / len(students)

        print("Количество учеников:", len(students))
        print("Сумма баллов:", total)
        print("Средний балл:", average)
        print("Максимальный балл:", maximum)
        
def change_score():
    name = input("Введите имя ученика: ")
    found = False

    for student in students:
        if student["name"] == name:
            found = True

            student["score"] = int(
                input("Введите новый балл: ")
            )

            save_students()

            print("Балл изменён и сохранён!")
            break

    if not found:
        print("Ученик не найден!")

def delete_student():
    name = input("Введите имя ученика для удаления: ")
    found = False

    for student in students:
        if student["name"] == name:
            found = True

            students.remove(student)
            save_students()

            print("Ученик удалён и изменения сохранены!")
            break

    if not found:
        print("Ученик не найден!")
        
def search_student():
    name = input("Введите имя ученика для поиска: ")
    found = False

    for student in students:
        if student["name"] == name:
            found = True
            print("Имя:", student["name"])
            print("Балл:", student["score"])
            break

    if not found:
        print("Ученик не найден!")
        
while True:
    print("\n===== УЧЁТ УЧЕНИКОВ =====")
    print("1. Показать всех учеников")
    print("2. Сортировка всех учеников")
    print("3. Добавить ученика")
    print("4. Показать статистику")
    print("5. Изменить балл ученика")
    print("6. Удалить ученика")
    print("7. Найти ученика")
    print("8. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        show_students()
        
    elif choice == "2":
    	sort_students()

    elif choice == "3":
        add_student()

    elif choice == "4":
        show_statistics()

    elif choice == "5":
        change_score()

    elif choice == "6":
        delete_student()
        
    elif choice == "7":
    	search_student()

    elif choice == "8":
        print("Программа завершена!")
        break

    else:
        print("Неверный выбор! Попробуйте ещё раз.")