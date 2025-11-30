from flask import Flask, render_template, request
import mysql.connector
import os

app = Flask(__name__)

DB_CONFIG = {
    "host": os.environ.get("MYSQL_HOST", "localhost"),
    "port": int(os.environ.get("MYSQL_PORT", 3306)),
    "database": os.environ.get("MYSQL_DATABASE", "sqli_demo"),
    "user": os.environ.get("MYSQL_USER", "appuser"),
    "password": os.environ.get("MYSQL_PASSWORD", "AppUserP@ss"),
}


def get_conn():
    return mysql.connector.connect(**DB_CONFIG)


@app.route("/")
def index():
    return render_template(
        "index.html",
        mode="secure",
        title="Secure SQL Injection Demo",
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    result = None
    error = None

    injected_query = (
        "SELECT id, username, role FROM users "
        "WHERE username = %s AND password = %s"
    )

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute(injected_query, (username, password))
            rows = cur.fetchall()
            cur.close()
            conn.close()

            if rows:
                result = rows
            else:
                error = "Невірний логін або пароль"
        except Exception as e:
            error = str(e)

    return render_template(
        "login.html",
        mode="secure",
        title="Safe login (parameterized)",
        injected_query=injected_query,
        error=error,
        result=result,
    )


@app.route("/search", methods=["GET", "POST"])
def search():
    result = None
    error = None
    term = ""

    injected_query = (
        "SELECT u.id, u.username, u.password "
        "FROM users u "
        "WHERE u.username LIKE %s"
    )

    if request.method == "POST":
        term = request.form.get("term", "")
        like_value = f"%{term}%"

        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute(injected_query, (like_value,))
            result = cur.fetchall()
            cur.close()
            conn.close()
        except Exception as e:
            error = str(e)

    return render_template(
        "search.html",
        mode="secure",
        title="Safe search (parameterized)",
        injected_query=injected_query,
        error=error,
        result=result,
        term=term,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
