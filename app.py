import os

DATA_DIR = "/data"

os.makedirs(os.path.join(DATA_DIR, "uploads"), exist_ok=True)
os.chdir(DATA_DIR)

print("SECRET_KEY найден: ", bool(os.getenv("SECRET_KEY")))

import lesson31

lesson31.create_database()

app = lesson31.app