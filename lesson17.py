import time

start = int(input("Задайте время (секунды): "))

print("Таймер запущен")

for number in range(start, 0, -1):    
    print(number)
    time.sleep(1)

print("Время вышло!")