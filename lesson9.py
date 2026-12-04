class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def show_info(self):
        print("Имя:", self.name)
        print("Балл:", self.score)

    def change_score (self, new_score):
        self.score = new_score
        print("Балл изменён!")

students = [
    Student("Иван", 250),
    Student("Сергей", 280),
    Student("Алексей", 290)
]

for student in students:
    student.show_info()
    print("-----------------")

for student in students:
    if student.score >= 290:
        student.show_info()
        print("----------------")

name = input("Введите имя ученика для удаления:")

found = False

for student in students:
    if student.name == name:
        students.remove(student)
        found = True
        print("Ученик удалён!")
        break

if not found:
    print("Ученик не найден!")

print("Оставшиеся ученики:")

for student in students:
    student.show_info()

print("Количество учеников:", len(students))

students[0].change_score(300)

print("После изменения:")
students[0].show_info()

name = input("Введите имя ученика:")

for student in students:
    if student.name == name:
        new_score = int(input("Введите новый балл:"))
        student.change_score(new_score)
        student.show_info()
        break

else:
    print("Ученик не найден!")

total = 0

for student in students:
    total += student.score

average = total / len(students)

maximum = students[0].score
best_student = students[0].name

for student in students:
    if student.score > maximum:
        maximum = student.score
        best_student = student.name

print("Сумма всех баллов", total)
print("Средний балл", average)
print("Лучший ученик:", best_student)
print("Максимальный балл:", maximum)