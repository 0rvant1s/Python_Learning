from students import Student, show_all_students, add_student

students = [
    Student("Иван", 250),
    Student("Сергей", 280),
    Student("Алексей", 290)
]

students[0].change_score(300)

add_student(students, "Дмитрий", 270)

show_all_students(students)