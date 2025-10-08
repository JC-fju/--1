from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3, json, os

app = Flask(__name__)
app.secret_key = "super-secret-key"

# === 建立資料夾 ===
os.makedirs("database", exist_ok=True)
os.makedirs("data", exist_ok=True)

DB_PATH = "database/users.db"
CONFIG_PATH = "data/config.json"


# === 初始化資料庫 ===
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()


# === 首頁 ===
@app.route("/")
def index():
    user = session.get("username", "訪客")
    return render_template("index.html", title="首頁", message=f"嗨，{user}！歡迎光臨 Flask 動態網站！")


# === 登入頁 ===
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cur.fetchone()
        conn.close()

        if user:
            session["username"] = username
            return redirect(url_for("index"))
        else:
            return render_template("login.html", error="帳號或密碼錯誤")
    return render_template("login.html")


# === 註冊頁 ===
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        try:
            cur.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
        except sqlite3.IntegrityError:
            conn.close()
            return render_template("register.html", error="此帳號已存在")
        conn.close()
        return redirect(url_for("login"))
    return render_template("register.html")


# === 登出 ===
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


# === JSON API (提供設定檔資料) ===
@app.route("/api/config")
def api_config():
    if not os.path.exists(CONFIG_PATH):
        with open(CONFIG_PATH, "w", encoding="utf-8") as f:
            json.dump({"site_name": "我的動態網站", "version": "1.0"}, f, ensure_ascii=False, indent=2)
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)


if __name__ == "__main__":
    app.run(debug=True)
