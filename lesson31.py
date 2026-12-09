from flask import Flask, request, render_template, redirect

import sqlite3

app = Flask(__name__)

DATABASE = "guestbook.db"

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

    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def home():
    error = None

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()

        if name and message:
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO messages (name, message) VALUES (?, ?)",
                (name, message)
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
        SELECT id, name, message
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

    return render_template(
        "guestbook.html",
        messages=messages,
        error=error
    )

@app.route("/delete/<int:message_id>", methods=["POST"])
def delete_message(message_id):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM messages WHERE id = ?",
        (message_id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

@app.route("/edit/<int:message_id>", methods=["GET", "POST"])
def edit_message(message_id):

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not message:
            return "Имя и сообщение не могут быть пустыми"

        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "UPDATE messages SET name = ?, message = ? WHERE id = ?",
            (name, message, message_id,)
    )

        conn.commit()
        conn.close()

        return redirect("/")

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, name, message FROM messages WHERE id = ?",
        (message_id,)
    )

    message = cursor.fetchone()

    conn.close()

    if message is None:
        return redirect("/")

    return render_template("edit_message.html", message=message)

if __name__ == "__main__":
    create_database()
    app.run(host="0.0.0.0", port=5000, debug=True)