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
        mode="vulnerable",
        title="Vulnerable SQL Injection Demo",
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    result = None
    error = None
    injected_query = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        injected_query = (
            f"SELECT id, username, role FROM users "
            f"WHERE username = '{username}' AND password = '{password}'"
        )

        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute(injected_query)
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
        mode="vulnerable",
        title="Vulnerable login",
        injected_query=injected_query,
        error=error,
        result=result,
    )


@app.route("/search", methods=["GET", "POST"])
def search():
    result = None
    error = None
    injected_query = None
    term = ""

    if request.method == "POST":
        term = request.form.get("term", "")

        injected_query = (
            "SELECT u.id, u.username, u.password "
            "FROM users u "
            f"WHERE u.username LIKE '%{term}%'"
        )

        try:
            conn = get_conn()
            cur = conn.cursor()
            cur.execute(injected_query)
            result = cur.fetchall()
            cur.close()
            conn.close()
        except Exception as e:
            error = str(e)

    return render_template(
        "search.html",
        mode="vulnerable",
        title="Vulnerable search",
        injected_query=injected_query,
        error=error,
        result=result,
        term=term,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
