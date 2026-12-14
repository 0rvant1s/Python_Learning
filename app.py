import os

DATA_DIR = "/data"

os.makedirs(os.path.join(DATA_DIR, "uploads"), exist_ok=True)
os.chdir(DATA_DIR)

import lesson31

app = lesson31.app