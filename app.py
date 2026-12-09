
from flask import Flask, render_template, request, redirect, url_for, session, flash
import mysql.connector
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from config import DB_CONFIG

app = Flask(__name__)
app.secret_key = "placement_analyzer_secret_key"


# DATABASE CONNECTION

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)


# LOGIN REQUIRED DECORATOR

def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "student_id" not in session:
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


# HOME PAGE

@app.route("/")
def home():
    return render_template("index.html")


# REGISTER PAGE

@app.route("/register", methods=["GET", "POST"])
def register():

    print("REGISTER FUNCTION STARTED")
    
    if request.method == "POST":

        name = request.form.get("full_name") or request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        if not name or not email or not password:
            return render_template("register.html",
                                   error="Please fill all fields.")

        password_hash = generate_password_hash(password)

        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            cursor.execute(
                "SELECT id FROM students WHERE email = %s",
                (email,)
            )

            existing_student = cursor.fetchone()

            if existing_student:
                cursor.close()
                connection.close()
                return render_template(
                    "register.html",
                    error="Email already registered."
                )

            cursor.execute(
                """INSERT INTO students
                (full_name, email, password_hash)
                VALUES (%s, %s, %s)""",
                (name, email, password_hash)
            )

            connection.commit()

            cursor.close()
            connection.close()

            return redirect(url_for("login"))

        except mysql.connector.Error as error:
            return render_template(
                "register.html",
                error="Database error: " + str(error)
            )

    return render_template("register.html")


# LOGIN PAGE

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM students WHERE email = %s",
            (email,)
        )

        student = cursor.fetchone()

        cursor.close()
        connection.close()

        if student and check_password_hash(
            student["password_hash"], password
        ):

            session["student_id"] = student["id"]
            session["student_name"] = student["full_name"]

            return redirect(url_for("dashboard"))

        return render_template(
            "login.html",
            error="Invalid email or password."
        )

    return render_template("login.html")


# STUDENT DASHBOARD

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


# STUDENT PROFILE

@app.route("/profile")
@login_required
def profile():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT full_name, email FROM students WHERE id = %s",
        (session["student_id"],)
    )

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    return render_template("profile.html", student=student)


# PLACEMENT PREDICTION

@app.route("/prediction", methods=["GET", "POST"])
@login_required
def prediction():
    return render_template("prediction.html")


# SKILL GAP ANALYSIS

@app.route("/skill-gap")
@login_required
def skill_gap():
    return render_template("skill_gap.html")


# LEARNING ROADMAP

@app.route("/roadmap")
@login_required
def roadmap():
    return render_template("roadmap.html")


# LOGOUT

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


# RUN APPLICATION

if __name__ == "__main__":
    app.run(debug=True)
