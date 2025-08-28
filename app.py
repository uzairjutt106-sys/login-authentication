from flask import Flask, render_template, request, redirect, url_for
import sqlite3
app = Flask(__name__)
DB_fILE = "users.db"
def get_db_connection():
    return sqlite3.Connection(DB_fILE)
def init_db():
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS user 
                   (username TEXT PRIMARY KEY,
                   PASSWORD TEXT NOT NULL)''')

    connection.commit()
    connection.close()

def get_user(username):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute(" SELECT * FROM users WHERE username = ?",(username,))
    
    user = cursor.fetchone()
    connection.close()
    return user

def save_user(username, password):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    connection.commit()
    connection.close()

def update_user_password(username, new_password):
    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute("UPDATE users SET password = ? WHERE username = ?", (new_password,username))
    connection.commit()
    connection.close()
@app.route("/")
def index():
    new_user = request.args.get("new_user")
    return render_template("login.html", new_user=new_user)
@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    user = get_user(username)
    if username in user and user[1] == password:
        return redirect(url_for("home"))
    else:
        return "Invalid credentials. Please go back and try again."


@app.route("/home")
def home():
    return "Welcome to your homepage!"

@app.route("/signup")
def signup_form():
    return render_template("signup.html")

@app.route("/signup", methods=["POST"])
def signup():
    username = request.form["username"]
    password = request.form["password"]

    if get_user(username):
        return "User already exists. Please go back and choose a different username."

    save_user(username, password)
    return redirect(url_for("index", new_user=username))

@app.route("/forgot-password")
def forgot_password_form():
    return render_template("forgot_password.html")

@app.route("/forgot-password", methods=["POST"])
def forgot_password():
    username = request.form["username"]
    new_password = request.form["new_password"]

    if not get_user(username):
        return "Username not found. Please go back and try again."

    update_user_password(username, new_password)
    return redirect(url_for("index", new_user=username))

if __name__ == "__main__":
    init_db()  
    app.run(host="0.0.0.0", port=5800, debug=True)