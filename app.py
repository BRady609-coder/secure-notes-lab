import os
import secrets
import sqlite3
from flask import Flask, g, redirect, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=False,
)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.db")

PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{title}</title>
  <style>
    body { font-family: Segoe UI, sans-serif; max-width: 36rem; margin: 2rem auto; }
    form { display: grid; gap: 0.5rem; margin: 1rem 0; }
    input, button { font: inherit; padding: 0.4rem; }
    .error { color: #9b1c1c; }
  </style>
</head>
<body>
  <h1>{title}</h1>
  {body}
</body>
</html>
"""


def escape(text):
    return (
        str(text)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def page(title, body):
    return PAGE.replace("{title}", escape(title)).replace("{body}", body)


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DB_PATH)
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            body TEXT NOT NULL
        );
        """
    )
    existing = db.execute(
        "SELECT id FROM users WHERE username = ?",
        ("demo",),
    ).fetchone()
    if existing is None:
        password = os.environ.get("DEMO_PASSWORD", "")
        if len(password) < 12:
            raise SystemExit(
                "Set DEMO_PASSWORD to at least 12 characters before the first run."
            )
        cur = db.execute(
            "INSERT INTO users (username, password_hash) VALUES (?, ?)",
            ("demo", generate_password_hash(password)),
        )
        db.execute(
            "INSERT INTO notes (user_id, body) VALUES (?, ?)",
            (cur.lastrowid, "Only this account can see this note."),
        )
    db.commit()
    db.close()


@app.after_request
def secure_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.errorhandler(500)
def hidden_error(_e):
    return page("Error", "<p>Something went wrong.</p>"), 500


@app.get("/")
def home():
    if session.get("user_id"):
        return redirect(url_for("notes"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        user = get_db().execute(
            "SELECT id, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
        ok = user is not None and check_password_hash(user["password_hash"], password)
        if not ok:
            error = "<p class='error'>Invalid username or password.</p>"
        else:
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = username
            return redirect(url_for("notes"))
    body = f"""
      {error}
      <form method="post">
        <label>Username <input name="username" autocomplete="username" required></label>
        <label>Password <input name="password" type="password" autocomplete="current-password" required></label>
        <button type="submit">Sign in</button>
      </form>
    """
    return page("Sign in", body)


@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/notes", methods=["GET", "POST"])
def notes():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("login"))
    db = get_db()
    if request.method == "POST":
        note = (request.form.get("body") or "").strip()
        if note:
            db.execute(
                "INSERT INTO notes (user_id, body) VALUES (?, ?)",
                (user_id, note[:500]),
            )
            db.commit()
        return redirect(url_for("notes"))
    rows = db.execute(
        "SELECT body FROM notes WHERE user_id = ? ORDER BY id",
        (user_id,),
    ).fetchall()
    items = "".join(f"<li>{escape(row['body'])}</li>" for row in rows)
    body = f"""
      <p>Signed in as {escape(session.get("username", "user"))}.</p>
      <ul>{items}</ul>
      <form method="post">
        <label>New note <input name="body" maxlength="500" required></label>
        <button type="submit">Save</button>
      </form>
      <form method="post" action="/logout"><button type="submit">Sign out</button></form>
    """
    return page("Notes", body)


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)