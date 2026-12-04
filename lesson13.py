from students import Student, show_all_students, add_student, search_student, change_student_score, delete_student, show_statistics, save_students, load_students

students = load_students()

def show_menu():
    print("\n===== УЧЁТ УЧЕНИКОВ =====")
    print("1. Показать всех учеников")
    print("2. Сортировка всех учеников")
    print("3. Добавить ученика")
    print("4. Показать статистику")
    print("5. Изменить балл ученика")
    print("6. Удалить ученика")
    print("7. Найти ученика")
    print("0. Выход")

while True:
    show_menu()

    choice = input("Выберите действие: ")

    if choice not in ["0", "1", "2", "3", "4", "5", "6", "7"]:
        print("Ошибка! Такого пункта меню нет")
        continue

    if choice == "1":
        show_all_students(students)

    elif choice == "3":
        name = input("Введите имя ученика: ")
        name = name.strip()

        if name == "":
            print("Ошибка! Имя не может быть пустым")

        else:
            duplicate = False
            
            for student in students:
                if student.name.lower() == name.lower():
                    duplicate = True
                    break
            
            if duplicate:
                print("Ошибка! Такой ученик уже зарегистрирован.")

            else:
                try:
                    score = int(input("Введите балл ученика: "))
                    
                    if score < 0 or score > 300:
                        print("Ошибка! Балл должен быть от 0 до 300!")
                    else:        
                        add_student(students, name, score)

                        save_students(students)

                except ValueError:
                    print("Ошибка! Нужно вводить только числа.")

    elif choice == "4":
        show_statistics(students)

    elif choice == "5":
        name = input("Введите имя ученика: ")
        name = name.strip()

        try:
            new_score = int(input("Введите новый балл: "))

            if new_score < 0 or new_score > 300:
                print("Ошибка! Балл должен быть от 0 до 300!")
            else:
                change_student_score(students, name, new_score)

                save_students(students)

        except ValueError:
            print("Ошибка! Нужно вводить только числа!")

    elif choice == "6":
        name = input("Введите имя ученика для удаления: ")
        name = name.strip()

        if name == "":
            print("Ошибка! Имя не может быть пустым")
        
        else:
            delete_student(students, name)

            save_students(students)

    elif choice == "7":
        name = input("Введите имя ученика для поиска: ")
        search_student(students, name)

    elif choice == "0":
        print("Программа завершена!")
        break