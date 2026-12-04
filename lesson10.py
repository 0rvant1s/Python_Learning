class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def show_info(self):
        print("Имя:", self.name)
        print("Балл:", self.score)

students = []

while True:    

    if len(students) >= 10:
        print("Достигнут лимит учеников!")
        break
    
    while True:
        name = input("Введите имя ученика:").strip()

        if name == "":
            print("Ошибка! Имя не может быть пустым.")
        else:
            break

    while True:
        try:
            score = int(input("Введите балл ученика:"))

            if score < 0 or score > 300:
                raise ValueError("Балл должен быть от 0 до 300!")

            break

        except ValueError as error:
            print("Ошибка:", error)
            print("Попробуйте ещё раз!")

    duplicate = False

    for student in students:
        if student.name.lower() == name.lower():
            duplicate = True
            break

    if duplicate:
        print("Ошибка! Такой ученик уже зарегистрирован.")
    else:
        student = Student(name, score)
        students.append(student)
        print("Ученик успешно зарегестрирован!")

    answer = input("Добавить ещё одного ученика? (да/нет):")

    if answer.lower() != "да":
        break

print("\nСписок всех учеников:")

for student in students:
    student.show_info()
    print("------------------")