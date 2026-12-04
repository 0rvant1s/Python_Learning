import os
from dotenv import load_dotenv

load_dotenv()

app_name = os.getenv("APP_NAME", "Моё приложение")
max_score = int(os.getenv("MAX_SCORE", "300"))
print("Тип максимального балла: ", type(max_score))

print("Название приложения: ", app_name)
print("Максимальный балл: ", max_score)

# Проверка работы Git и GitHub

# Это эксперимент в тестовой ветке