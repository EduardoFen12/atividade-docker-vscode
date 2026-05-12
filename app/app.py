import sqlite3
from pathlib import Path

from flask import Flask, redirect, render_template, request, url_for


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "database.db"

app = Flask(__name__)


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    connection = get_connection()
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL
        )
        """
    )
    connection.commit()
    connection.close()


@app.route("/")
def index():
    connection = get_connection()
    tasks = connection.execute("SELECT id, title FROM tasks ORDER BY id DESC").fetchall()
    connection.close()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    if title:
        connection = get_connection()
        connection.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
        connection.commit()
        connection.close()
    return redirect(url_for("index"))


@app.route("/delete/<int:id>")
def delete_task(id):
    connection = get_connection()
    connection.execute("DELETE FROM tasks WHERE id = ?", (id,))
    connection.commit()
    connection.close()
    return redirect(url_for("index"))


init_db()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
