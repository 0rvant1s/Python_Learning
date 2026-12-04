import sqlite3

connection = None

try:
    connection = sqlite3.connect("my_database.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    print("Запрос выполнен успешно!")

except sqlite3.Error as error:
    print("Ошибка базы данных: ", error)

finally:
    if connection:
        connection.close()

        print("Соединение с базой данных закрыто")