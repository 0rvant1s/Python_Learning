import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_NAME = os.getenv("DATABASE_NAME", "my_database.db")

MAX_SCORE = int(os.getenv("MAX_SCORE","300"))

MIN_SCORE = int(os.getenv("MIN_SCORE", "0"))

APP_NAME = os.getenv("APP_NAME", "Учёт учеников")