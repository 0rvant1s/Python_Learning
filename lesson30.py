from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    name = ""
    greeting = ""

    if request.method == "POST":
        name = request.form.get("name","").strip()
        if name:
            greeting = f"Привет, {name}!"
        else:
            greeting = "Пожалуйста, введи своё имя"

    return render_template(
        "index.html",
        greeting=greeting
    )

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contacts")
def contacts():
    return render_template("contacts.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)