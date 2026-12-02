from flask import Flask, render_template, request
import sqlite3
from pathlib import Path

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("lab.db")

def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with get_db() as db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS notes "
            "(id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL)"
        )
        count = db.execute("SELECT COUNT(*) FROM notes").fetchone()[0]
        if count == 0:
            db.executemany(
                "INSERT INTO notes (title) VALUES (?)",
                [("Welcome to the local security lab",),
                 ("Review parameterized queries",)]
            )

@app.route("/", methods=["GET", "POST"])
def index():
    message = ""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if not title:
            message = "Please enter a note."
        elif len(title) > 100:
            message = "Keep the note under 100 characters."
        else:
            # Parameterized query: user input is data, not SQL code.
            with get_db() as db:
                db.execute("INSERT INTO notes (title) VALUES (?)", (title,))
            message = "Note added."
    with get_db() as db:
        notes = db.execute("SELECT id, title FROM notes ORDER BY id DESC").fetchall()
    # Jinja auto-escapes values rendered in HTML templates by default.
    return render_template("index.html", notes=notes, message=message)

if __name__ == "__main__":
    initialize_database()
    # Local-only development server. Do not expose this lab to the internet.
    app.run(host="127.0.0.1", port=5000, debug=False)
