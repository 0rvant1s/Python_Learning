import sqlite3
import logging
from config import DATABASE_NAME, MIN_SCORE, MAX_SCORE

logging.basicConfig(
    filename="students.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def create_database():

    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            score INTEGER
        )
        """)

        connection.commit()

        print("База данных успешно создана!")

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
    
    finally:
        if connection:
            connection.close()

def add_student(name, score):
    if score < MIN_SCORE or score > MAX_SCORE:
        print(f"Ошибка! Баллы должны быть от {MIN_SCORE} до {MAX_SCORE}")
        return
        
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO students (name, score) VALUES (?, ?)",
            (name, score)
        )

        connection.commit()

        print("Ученик добавлен")

        logging.info(f"Добавлен ученик: {name}, баллы: {score}")

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
        logging.error(f"Ошибка при добавлении ученика: {error}")

    finally:
        if connection:
            connection.close()

def show_students():
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM students")
        students = cursor.fetchall()

        logging.info(f"Запрошен список учеников. Количество записей: {len(students)}")

        for student in students:
            print("ID: ", student[0])
            print("Имя: ", student[1])
            print("Баллы: ", student[2])
            print("--------------------")
            
    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
        logging.error(f"Ошибка при просмотре списка учеников: {error}")
    
    finally:
        if connection:
            connection.close()

def search_student(name):
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE name = ?",
            (name,)
        )

        student = cursor.fetchone()

        if student:
            print("ID: ", student[0])
            print("Имя: ", student[1])
            print("Баллы: ", student[2])
            logging.info(f"Найден ученик: {name}")
        else:
            print("Ученик не найден")
            logging.warning(f"Попытка найти несуществующего ученика: {name}")

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
        logging.error(f"Ошибка при поиске ученика {name}: {error}")
        
    finally:
        if connection:
            connection.close()

def change_score(name, new_score):
    if new_score < MIN_SCORE or new_score > MAX_SCORE:
            print(f"Ошибка! Баллы должны быть от {MIN_SCORE} до {MAX_SCORE}")
            return
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute(
            "UPDATE students SET score = ? WHERE name = ?",
            (new_score, name)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Баллы успешно изменены")
            logging.info(f"Изменены баллы ученика {name}: новые баллы - {new_score}")
        else:
            print("Ученик не найден")
            logging.warning(f"Попытка изменить баллы несуществующего ученика: {name}")

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
        logging.error(f"Ошибка при изменении баллов ученика {name}: {error}")
            
    finally:
        if connection:
            connection.close()

def student_exsists(name):

    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM students WHERE name = ?",
            (name,)
        )

        result = cursor.fetchone()

        return result is not None

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
        return False
                        
    finally:
        if connection:
            connection.close()

def delete_student(name):

    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM students WHERE name = ?",
            (name,)
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Ученик успешно удалён")
            logging.info(f"Удалён ученик: {name}")
        else:
            print("Ученик не найден")
            logging.warning(f"Попытка удалить несуществующего ученика: {name}")

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
        logging.error(f"Ошибка при удалении ученика {name}: {error}")
                
    finally:
        if connection:
            connection.close()

def sort_students(field, order):
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        columns = {
            "1": "id",
            "2": "score",
            "3": "name"
        }

        directions = {
            "1": "DESC",
            "2": "ASC"
        }

        column = columns[field]
        direction = directions[order]

        cursor.execute(
            f"SELECT * FROM students ORDER BY {column} {direction}"
        )

        students = cursor.fetchall()

        for student in students:
            print("ID: ", student[0])
            print("Имя: ", student[1])
            print("Баллы: ", student[2])
            print("--------------------")

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)

    except (KeyError, TypeError) as error:
        print("Ошибка параметров сортировки: ", error)
                
    finally:
        if connection:
            connection.close()

def filter_students_by_score(min_score=None, max_score=None):

    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        if min_score is not None and max_score is not None:
            cursor.execute(
                "SELECT * FROM students WHERE score >= ? AND score <= ?",
                (min_score, max_score)
            )

        elif min_score is not None:
            cursor.execute(
                "SELECT * FROM students WHERE score >= ?",
                (min_score,)
            )

        elif max_score is not None:
            cursor.execute(
                "SELECT * FROM students WHERE score <= ?",
                (max_score,)
            )

        else:
            print("Необходимо указать хотя бы одно ограничение")
            connection.close()
            return

        students = cursor.fetchall()

        if not students:
            print("Подходящие ученики не найдены")

        for student in students:
            print("ID: ", student[0])
            print("Имя: ", student[1])
            print("Баллы: ", student[2])
            print("--------------------")
        
    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
                    
    finally:
        if connection:
            connection.close()

def filter_students_by_letter(letter):
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        connection.create_function("CASEFOLD", 1, str.casefold)

        cursor.execute(
            "SELECT * FROM students WHERE CASEFOLD(name) LIKE CASEFOLD(?)",
            (letter + "%",)
        )

        students = cursor.fetchall()

        if not students:
            print("Ученики не найдены")

        for student in students:
            print("ID: ", student[0])
            print("Имя: ", student[1])
            print("Баллы: ", student[2])
            print("--------------------")
            
    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
                        
    finally:
        if connection:
            connection.close()

def filter_students_by_id(min_id=None, max_id=None):
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()
        
        if min_id is not None and max_id is not None:
            cursor.execute(
                "SELECT * FROM students WHERE id >= ? AND id <= ?",
                (min_id, max_id)
            )
        
        elif min_id is not None:
            cursor.execute(
                "SELECT * FROM students WHERE id >= ?",
                (min_id,)
            )
        
        elif max_id is not None:
            cursor.execute(
                "SELECT * FROM students WHERE id <= ?",
                (max_id,)
            )
        
        else:
            print("Необходимо указать хотя бы одно ограничение")
            connection.close()
            return
        
        students = cursor.fetchall()
        
        if not students:
            print("Подходящие ученики не найдены")
        
        for student in students:
            print("ID: ", student[0])
            print("Имя: ", student[1])
            print("Баллы: ", student[2])
            print("--------------------")
            
    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
                        
    finally:
        if connection:
            connection.close()

def count_students():
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM students")

        result = cursor.fetchone()

        if result[0] == 0:
            print("Список пуст. Учеников пока нет")
        else:    
            print("Количество учеников: ", result[0])

    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
                        
    finally:
        if connection:
            connection.close()

def average_score():
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()
        
        cursor.execute("SELECT AVG(score) FROM students")
        
        result = cursor.fetchone()

        if result[0] is None:
            print("Список пуст. Невозможно вычислить средний балл")
        else:    
            print("Средний балл: ", round(result[0], 2))
    
    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
                        
    finally:
        if connection:
            connection.close()

def score_statistics():
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()
            
        cursor.execute(
            "SELECT MAX(score), MIN(score) FROM students"
        )
            
        result = cursor.fetchone()

        if result[0] is None:
            print("Список пуст. Невозможно вычислить максимальный и минимальный балл")
        else:    
            print("Максимальный балл: ", result[0])
            print("Минимальный балл: ", result[1])
        
    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
                        
    finally:
        if connection:
            connection.close()

def total_score():
    
    connection = None

    try:
        connection = sqlite3.connect(DATABASE_NAME)
        cursor = connection.cursor()
                
        cursor.execute("SELECT SUM(score) FROM students")
                
        result = cursor.fetchone()

        if result[0] is None:
            print("Список пуст. Сумма баллов равна 0")
        else:    
            print("Сумма всех баллов: ", result[0])
            
    except sqlite3.Error as error:
        print("Ошибка базы данных: ", error)
                        
    finally:
        if connection:
            connection.close()