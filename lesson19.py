name = input("Введите своё имя: ")

with open("my_file.txt", "a", encoding="utf-8") as file:
    file.write("\n" + name)

print("Информация обновлена!")

with open("my_file.txt", "r", encoding="utf-8") as file:
    content = file.read()

print("Содержимое файла: ")
print(content)

count = 0

with open("my_file.txt", "r", encoding="utf-8") as file:
    for line in file:
        count += 1

print("Количество строк: ", count)