import os
import uuid
import shutil
import zipfile
from dotenv import load_dotenv
from flask import Flask, request, render_template, redirect, session, send_from_directory, abort, flash
from flask_wtf.csrf import CSRFProtect
from PIL import Image, UnidentifiedImageError
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename

import sqlite3

app = Flask(__name__)
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Typy-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"

    return response

app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 *1024
load_dotenv()
app.secret_key = os.getenv("SECRET_KEY")
csrf = CSRFProtect(app)

app.config["UPLOAD_FOLDER"] = os.getenv(
    "UPLOAD_FOLDER",
    "uploads"
)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}

def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )

DATABASE = os.getenv("DATABASE_PATH", "guestbook.db")

def create_database():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("PRAGMA table_info(messages)")
    columns = [column[1] for column in cursor.fetchall()]

    if "user_id" not in columns:
        cursor.execute(
            "ALTER TABLE messages ADD COLUMN user_id INTEGER"
        )

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            filename TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def create_backup():
    backup_folder = "backups"

    os.makedirs(backup_folder, exist_ok=True)

    backup_name = datetime.now().strftime(
        "backup_%Y-%m-%d_%H-%M-%S.zip"
    )

    backup_path = os.path.join(
        backup_folder,
        backup_name
    )

    backup_database = os.path.join(
        backup_folder,
        "guestbook_backup.db"
    )

    source = sqlite3.connect(DATABASE)
    destination = sqlite3.connect(backup_database)

    source.backup(destination)

    destination.close()
    source.close()

    with zipfile.ZipFile(
        backup_path,
        "w",
        zipfile.ZIP_DEFLATED
    ) as archive:
        archive.write(
            backup_database,
            "guestbook.db"
        )

        uploads_folder = app.config["UPLOAD_FOLDER"]

        if os.path.exists(uploads_folder):
            for root, dirs, files in os.walk(uploads_folder):
                for file in files:
                    file_path = os.path.join(root, file)
                    archive.write(file_path, os.path.relpath(file_path, os.path.dirname(uploads_folder))
                    )

    os.remove(backup_database)

    return backup_path

def test_restore_backup(backup_path):
    test_database = "guestbook_test.db"

    with zipfile.ZipFile(backup_path, "r") as archive:
        archive.extract("guestbook.db", "backups/restore_test")

        restored_file = os.path.join(
            "backups",
            "restore_test",
            "guestbook.db"
        )

        shutil.copy2(restored_file, test_database)

        conn = sqlite3.connect(test_database)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )

        tables = cursor.fetchall()

        conn.close()

        return tables

def register_user(username, password):
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    password_hash = generate_password_hash(password)

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password_hash)
        )
        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()

@app.route("/", methods=["GET", "POST"])
def home():
    error = None

    if request.method == "POST":

        if "user_id" not in session:
            return redirect("/login")
        
        name = session["username"]
        message = request.form.get("message", "").strip()

        if name and message:
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO messages (name, message, user_id) VALUES (?, ?, ?)",
                (name, message, session["user_id"])
            )

            conn.commit()
            conn.close()

            print("Сообщение сохранено!")

            return redirect("/")

        else:
            error = "Имя и сообщение не могут быть пустыми"
    
    search = request.args.get("search", "").strip()
    sort_order = request.args.get("sort", "DESC")
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    if sort_order not in ("ASC", "DESC"):
        sort_order = "DESC"
    
    cursor.execute(
        f"""
        SELECT id, name, message, user_id
        FROM messages
        ORDER BY id {sort_order}
        """
    )

    messages = cursor.fetchall()
    conn.close()
    
    if search:
        search = search.casefold()

        messages = [
            message for message in messages
            if search in message[1].casefold()
            or search in message[2].casefold()
        ]

    per_page = request.args.get("per_page", 5, type=int)

    if per_page not in (5, 10, 20):
        per_page = 5

    page = request.args.get("page", 1, type=int)

    if page < 1:
        page = 1

    total_messages = len(messages)
    total_pages = (total_messages + per_page - 1) // per_page

    if total_pages > 0 and page > total_pages:
        page = total_pages

    start = (page - 1) * per_page
    end = start + per_page

    first_message = start + 1
    last_message = min(start + per_page, total_messages)

    messages = messages[start:end]

    return render_template(
        "guestbook.html",
        messages=messages,
        error=error,
        page=page,
        total_pages=total_pages,
        search=search,
        sort_order=sort_order,
        per_page=per_page,
        first_message=first_message,
        last_message=last_message,
        total_messages=total_messages
    )

@app.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            error = "Заполни все поля"

        elif len(password) < 8:
            error = "Пароль должен содержать минимум 8 символов"

        else:
            if register_user(username, password):
                return redirect("/login")
            else:
                error = "Такой логин уже существует"

    return render_template("register.html", error=error)

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT id, username, password FROM users WHERE username = ?",
            (username,)
        )

        user = cursor.fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session["user_id"] = user[0]
            session["username"] = user[1]
            return redirect("/")
        else:
            error = "Неверный логин или пароль"

    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/profile")
def profile():
    if "user_id" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, message FROM messages WHERE user_id = ? ORDER BY id DESC",
        (session["user_id"],)
    )

    messages = cursor.fetchall()
    conn.close()

    return render_template(
        "profile.html",
        username=session["username"],
        messages=messages,
        total_messages=len(messages)
    )

def is_valid_image(file):
    allowed_formats = {
        ".jpg": "JPEG",
        ".jpeg": "JPEG",
        ".png": "PNG",
        ".webp": "WEBP",
        ".gif": "GIF",
    }

    extension = os.path.splitext(file.filename)[1].lower()
    excepted_format = allowed_formats.get(extension)

    if excepted_format is None:
        return False

    try:
        image = Image.open(file.stream)

        if image.format != excepted_format:
            return False

        image.verify()
        file.stream.seek(0)

        return True

    except (UnidentifiedImageError, OSError, ValueError):
        file.stream.seek(0)
        return False

@app.route("/upload", methods=["GET", "POST"])
def upload_file():
    if "user_id" not in session:
        return redirect("/login")

    error = None
    success = None
    filename = None

    if request.method == "POST":
        files = request.files.getlist("images")
        files = [file for file in files if file.filename]

        if not files:
            error ="Выбери хотя бы одну фотографию"

        elif any(not allowed_file(file.filename) for file in files):
            error = "Можно загружать только изображения разрешённых форматов"
        elif any(not is_valid_image(file) for file in files):
            error = "Один или несколько файлов не являются корректными изображениями"

        else:
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            uploaded_count = 0

            for file in files:
                filename = secure_filename(file.filename)

                file_path = os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )

                file.save(file_path)

                cursor.execute(
                    """INSERT INTO images (filename, user_id) VALUES (?, ?)""",
                    (filename, session["user_id"])
                )

                uploaded_count += 1

            conn.commit()
            conn.close()

            flash(f"Успешно загружено фотографий: {uploaded_count}", "success")
            return redirect("/upload")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()    
    
    cursor.execute(
        """
        SELECT filename
        FROM images
        WHERE user_id = ?
        ORDER BY id DESC
        """,
        (session["user_id"],)
    )

    images = [row[0] for row in cursor.fetchall()]
    conn.close()
    
    return render_template(
        "upload.html",
        error=error,
        success=success,
        filename=filename,
        images=images
    )

@app.errorhandler(413)
def too_large(error):
    flash(
        "Файл слишком большой. Максимальный размер запроса - 10 МБ",
        "error"
    )
    return redirect("/upload")

@app.route("/delete-image/<filename>", methods=["POST"])
def delete_image(filename):
    if "user_id" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM images WHERE filename = ? AND user_id = ?",
        (filename, session["user_id"])
    )

    image = cursor.fetchone()

    if image is None:
        conn.close()
        abort(404)

    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )

    if os.path.exists(file_path):
        os.remove(file_path)

    cursor.execute(
        "DELETE FROM images WHERE filename = ? AND user_id = ?",
        (filename, session["user_id"])
    )

    conn.commit()
    conn.close()

    return redirect("/upload")

@app.route("/uploads/<filename>")
def uploaded_file(filename):
    if "user_id" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id FROM images WHERE filename = ? AND user_id = ?",
        (filename, session["user_id"])
    )

    image = cursor.fetchone()
    conn.close()

    if image is None:
        return "Изображение не найдено или нет доступа", 404
    
    return send_from_directory(
        app.config["UPLOAD_FOLDER"],
        filename
    )

@app.route("/delete/<int:message_id>", methods=["POST"])
def delete_message(message_id):

    if "user_id" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM messages WHERE id = ? AND user_id = ?",
        (message_id, session["user_id"])
    )

    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/edit/<int:message_id>", methods=["GET", "POST"])
def edit_message(message_id):
    if "user_id" not in session:
        return redirect("/login")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, name, message, user_id FROM messages WHERE id = ? AND user_id = ?",
        (message_id, session["user_id"])
    )

    message = cursor.fetchone()
    conn.close()

    if message is None:
        return redirect("/")
    
    if request.method == "POST":
        new_message = request.form.get("message", "").strip()

        if not new_message:
            return "Сообщение не может быть пустым"

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE messages SET name = ?, message = ? WHERE id = ? AND user_id = ?",
            (session["username"], new_message, message_id, session["user_id"])
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("edit_message.html", message=message)

@app.route("/profile/edit", methods=["GET", "POST"])
def edit_profile():
    if "user_id" not in session:
        return redirect("/login")

    error = None
    success = None

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        current_password = request.form.get("current_password", "")
        new_password = request.form.get("new_password", "")

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password FROM users WHERE id = ?",
            (session["user_id"],)
        )

        user = cursor.fetchone()

        if not user or not check_password_hash(user[0], current_password):
            error = "Неверный текущий пароль"
        elif not username:
            error = "Логин не может быть пустым"
        elif new_password and len(new_password) < 8:
            error = "Новый праоль должен содержать минимум 8 символов"
        else:
            try:
                if new_password:
                    password_hash = generate_password_hash(new_password)
                else:
                    password_hash = user[0]

                cursor.execute(
                    "UPDATE users SET username = ?, password = ? WHERE id = ?",
                    (username, password_hash, session["user_id"])
                )

                conn.commit()
                session["username"] = username
                success = "Данные профиля успешно обновлены"

            except sqlite3.IntegrityError:
                error = "Такой логин уже существует"

        conn.close()

    return render_template(
        "edit_profile.html",
        username=session["username"],
        error=error,
        success=success
    )

@app.route("/profile/delete", methods=["GET", "POST"])
def delete_profile():
    if "user_id" not in session:
        return redirect("/login")

    error = None

    if request.method == "POST":
        password = request.form.get("password", "")

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password FROM users WHERE id = ?",
            (session["user_id"],)
        )

        user = cursor.fetchone()

        if user and check_password_hash(user[0], password):
            cursor.execute(
                "DELETE FROM messages WHERE user_id = ?",
                (session["user_id"],)
            )

            cursor.execute(
                "DELETE FROM users WHERE id = ?",
                (session["user_id"],)
            )

            conn.commit()
            conn.close()

            session.clear()
            return redirect("/")

        else:
            error = "Неверный пароль"

        conn.close()

    return render_template("delete_profile.html", error=error)

if __name__ == "__main__":
    create_database()
    debug_mode = os.getenv("FLASK_DEBUG", "False") == "True"
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000)),
        debug=debug_mode
    )