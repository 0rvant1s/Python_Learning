import logging

logging.basicConfig(
    filename="app.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logging.info("Программа запущена")
logging.warning("Это предупреждение")
logging.error("Произошла ошибка")

logging.debug("Подробная отладочная информация")
logging.info("Пользователь открыл меню")
logging.critical("Критическая ошибка программы")

try:
    number = int(input("Введи целое число: "))

    print("Ты ввёл: ", number)
    logging.info(f"Пользователь ввёл число: {number}")

except ValueError:
    print("Ошибка! Нужно ввести целое число")
    logging.error("Пользователь ввёл неправильное значение")