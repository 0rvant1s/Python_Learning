import logging
from config import APP_NAME, MIN_SCORE, MAX_SCORE
from database import create_database, add_student, show_students, search_student, change_score, student_exsists, delete_student, sort_students, filter_students_by_score, filter_students_by_letter, filter_students_by_id, count_students, average_score, score_statistics, total_score

create_database()

def get_integer(prompt):
    while True:
        try:
            number = int(input(prompt))
            return number
        except ValueError:
            print("Ошибка! Нужно вводить только целое число")

def get_number(prompt):
    while True:
        try:
            number = float(input(prompt).replace(",", "."))
            return number
        except ValueError:
            print("Ошибка! Нужно вводить число") 

while True:
    print(f"\n===== {APP_NAME} =====")
    print("1. Добавить ученика")
    print("2. Показать всех учеников")
    print("3. Найти ученика")
    print("4. Изменить баллы")
    print("5. Удалить ученика")
    print("6. Сортировать учеников")
    print("7. Фильтрация учеников")
    print("8. Статистика")
    print("0. Выход")

    choice = input("Выбери действие: ")

    if choice == "1":      
        while True:
            name = input("Введите имя ученика: ").strip()

            if not name:
                print("Ошибка! Имя не может быть пустым")
                continue

            break

        while True:
            score = get_number("Введите количество баллов: ")
            
            if score < MIN_SCORE or score > MAX_SCORE:
                print(f"Ошибка! Баллы должны быть от {MIN_SCORE} до {MAX_SCORE}")
                continue

            break

        add_student(name, score)

    elif choice == "2":      
        show_students()

    elif choice == "3":

        while True:
            search_name = input("Кого нужно найти? ").strip()

            if not search_name:
                print("Ошибка! Имя не может быть пустым")
                continue
            if not student_exsists(search_name):
                print("Ученик с таким именем в списке не найден")
                logging.warning(f"Попытка найти несуществующего ученика: {search_name}")
                continue
            
            break

        search_student(search_name)

    elif choice == "4":

        while True:
            name = input("Чьи баллы нужно изменить? ").strip()

            if not name:
                print("Ошибка! Имя не может быть пустым")
                continue
            if not student_exsists(name):
                print("Ученик с таким именем в списке не найден")
                logging.warning(f"Попытка изменить баллы несуществующего ученика: {name}")
                continue

            break

        while True:
            new_score = get_number("Введи новые баллы: ")
            
            if new_score < MIN_SCORE or new_score > MAX_SCORE:
                print(f"Ошибка! Баллы должны быть от {MIN_SCORE} до {MAX_SCORE}")
                continue

            break

        change_score(name, new_score)

    elif choice == "5":      
        
        while True:
            delete_name = input("Какого ученика удалить? ").strip()

            if not delete_name:
                print("Ошибка! Имя не может быть пустым")
                continue
            if not student_exsists(delete_name):
                print("Ученик с таким именем в списке не найден")
                logging.warning(f"Попытка удалить несуществующего ученика: {delete_name}")
                continue
            
            break

        print(f"Ты действительно хочешь удалить ученика {delete_name}?")
        print("1. Да")
        print("2. Нет")

        confirm = input("Выбери действие: ")

        if confirm == "1":
            delete_student(delete_name)
        elif confirm == "2":
            print("Удаление отменено")
        else:
            print("Неверный выбор. Удаление отменено")

    elif choice == "6":
        
        while True:
            print("1. Сортировать по ID")
            print("2. Сортировать по баллу")
            print("3. Сортировать по имени")

            field = input("Выбери способ сортировки: ")

            if field in ("1", "2", "3"):
                break

            print("Неверный выбор! Попробуй ещё раз")

        while True:
            print("1. По убыванию")
            print("2. По возрастанию")

            order = input("Выберите порядок сортировки: ")

            if order in ("1", "2"):
                break

            print("Неверный выбор! Попробуй ещё раз")
            
        sort_students(field, order)

    elif choice == "7":
        while True:
            print("\n===== ФИЛЬТРАЦИЯ =====")
            print("1. Фильтрация по ID")
            print("2. Фильтрация по первой букве")
            print("3. Фильтрация по баллам")
            print("4. Вернуться в главное меню")

            choice = input("Выбери действие: ")

            if choice == "1":
                print("1. Установить минимальный ID: ")
                print("2. Установить максимальный ID: ")
                print("3. Установить минимальный и максимальный ID: ")
            
                filter_choice = input("Выбери вариант: ")
            
                if filter_choice == "1":
                    min_id = get_integer("Введи минимальный ID: ")
            
                    filter_students_by_id(min_id=min_id)
            
                elif filter_choice == "2":
                    max_id = get_integer("Введи максимальный ID: ")
                
                    filter_students_by_id(max_id=max_id)
                       
                elif filter_choice == "3":

                    while True:
                        min_id = get_integer("Введи минимальный ID: ")
                        max_id = get_integer("Введи максимальный ID: ")

                        if min_id > max_id:
                            print("Ошибка! Минимальный ID не может быть больше максимального")
                            continue

                        break
            
                    filter_students_by_id(min_id, max_id)

                else:
                    print("Неверный выбор")
            
            elif choice == "2":
                letter = input("Введи первую букву имени: ").strip()

                if letter:
                    filter_students_by_letter(letter)
                else:
                    print("Необходимо ввести букву")

            elif choice == "3":
                print("1. Установить минимальный балл: ")
                print("2. Установить максимальный балл: ")
                print("3. Установить минимальный и максимальный балл: ")
    
                filter_choice = input("Выбери вариант: ")
    
                if filter_choice == "1":
                    min_score = get_number("Введи минимальный балл: ")
    
                    filter_students_by_score(min_score=min_score)
    
                elif filter_choice == "2":
                    max_score = get_number("Введи максимальный балл: ")
        
                    filter_students_by_score(max_score=max_score)
    
                elif filter_choice == "3":

                    while True:
                        min_score = get_number("Введи минимальный балл: ")
                        max_score = get_number("Введи максимальный балл: ")

                        if min_score > max_score:
                            print("Ошибка! Минимальный балл не может быть больше максимального")
                            continue

                        break
    
                    filter_students_by_score(min_score, max_score)

                else:
                    print("Необходимо ввести хоть одно значение")

            elif choice == "4":
                break

            else:
                print("Неверный выбор")

    elif choice == "8":
        while True:
            print("\n===== СТАТИСТИКА =====")
            print("1. Количество учеников")
            print("2. Средний балл")
            print("3. Максимальный и минимальный баллы")
            print("4. Сумма всех баллов")
            print("5. Вернуться в главное меню")

            statistics_choice = input("Выбери действие: ")

            if statistics_choice == "1":
                count_students()

            elif statistics_choice == "2":
                average_score()

            elif statistics_choice == "3":
                score_statistics()

            elif statistics_choice == "4":
                total_score()

            elif statistics_choice == "5":
                break

            else:
                print("Неверный выбор!")

    elif choice == "0":
        print("Программа завершена")
        break

    else:
        print("Неверный выбор! Попробуй ещё раз")