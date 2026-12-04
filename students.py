import json

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def show_info(self):
        print("Имя:", self.name)
        print("Балл:", self.score)

    def change_score(self, new_score):
        self.score = new_score
        print("Балл ученика изменён!")

def show_all_students(students):
    for student in students:
        student.show_info()

def add_student(students, name, score):
    student = Student(name, score)
    students.append(student)
    print("Ученик успешно добавлен!")

def search_student(students, name):
    for student in students:
        if student.name.lower() == name.lower():
            print("Имя: ", student.name)
            print("Балл: ", student.score)
            return

    print("Ученик не найден!")

def change_student_score(students, name, new_score):
    for student in students:
        if student.name.lower() == name.lower():
            student.change_score(new_score)
            return

    print("Ученик не найден!")

def delete_student(students, name):
    for student in students:
        if student.name.lower () == name.lower():
            students.remove(student)
            print("Ученик удалён!")
            return

    print("Ученик не найден!")

def show_statistics(students):
    if len(students) == 0:
        print("Список учеников пуст!")
        return

    total = 0

    for student in students:
        total += student.score

    average = total / len(students)
    maximum = max(student.score for student in students)

    print("Количество учеников: ", len(students))
    print("Сумма баллов: ", total)
    print("Средний балл: ", average)
    print("Максимальный балл: ", maximum)

def save_students(students):
    data = []

    for student in students:
        data.append({
            "name": student.name,
            "score": student.score
        })

    with open("lesson13_students.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

    print("Данные успешно сохранены!")

def load_students():
    try:
        with open("lesson13_students.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        students = []

        for item in data:
            student = Student(item["name"], item["score"])
            students.append(student)

        return students

    except FileNotFoundError:
        return []