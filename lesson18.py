import random

secret_number = random.randint(1, 10)

print("Я загадал число от 1 до 10")
print("У тебя 3 попытки!")

for attempt in range(3):
    guess = int(input("Попробуй угадать: "))

    if guess == secret_number:
        print("Поздравляю! Ты угадал!")
        print("Количество попыток: ", attempt + 1)
        break
    elif guess < secret_number:
        print("Моё число больше")
    else:
        print("Моё число меньше")

else:
    print("Не угадал!")
    print("Я загадал число: ", secret_number) 