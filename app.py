from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "educore_secret_key"

import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "database.db")

def get_db_connection():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        ).fetchone()

        conn.close()

        if user:
            session["user"] = username
            return redirect(url_for("dashboard"))

        flash("Invalid username or password", "danger")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()

    total_students = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    recent_students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC LIMIT 5"
    ).fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        recent_students=recent_students
    )

@app.route("/students")
def students():

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()

    students = conn.execute(
        "SELECT * FROM students ORDER BY id DESC"
    ).fetchall()

    conn.close()

    return render_template(
        "students.html",
        students=students
    )

@app.route("/add", methods=["GET", "POST"])
def add_student():

    if "user" not in session:
        return redirect("/")

    if request.method == "POST":

        name = request.form["name"]
        roll = request.form["roll"]
        course = request.form["course"]
        semester = request.form["semester"]
        email = request.form["email"]
        phone = request.form["phone"]

        conn = get_db_connection()

        conn.execute("""
        INSERT INTO students
        (name, roll, course, semester, email, phone)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (name, roll, course, semester, email, phone))

        conn.commit()
        conn.close()

        flash("Student Added Successfully!", "success")

        return redirect("/students")

    return render_template("add_student.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()

    if request.method == "POST":

        name = request.form["name"]
        roll = request.form["roll"]
        course = request.form["course"]
        semester = request.form["semester"]
        email = request.form["email"]
        phone = request.form["phone"]

        conn.execute("""
        UPDATE students
        SET
        name=?,
        roll=?,
        course=?,
        semester=?,
        email=?,
        phone=?
        WHERE id=?
        """,
        (name, roll, course, semester, email, phone, id))

        conn.commit()
        conn.close()

        flash("Student Updated Successfully!", "success")

        return redirect("/students")

    student = conn.execute(
        "SELECT * FROM students WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit_student.html",
        student=student
    )

@app.route("/delete/<int:id>")
def delete_student(id):

    if "user" not in session:
        return redirect("/")

    conn = get_db_connection()

    conn.execute(
        "DELETE FROM students WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    flash("Student Deleted Successfully!", "warning")

    return redirect("/students")

@app.route("/search")
def search():

    if "user" not in session:
        return redirect("/")

    query = request.args.get("query")

    conn = get_db_connection()

    students = conn.execute("""
    SELECT *
    FROM students
    WHERE
    name LIKE ?
    OR roll LIKE ?
    OR course LIKE ?
    """,
    (
        f"%{query}%",
        f"%{query}%",
        f"%{query}%"
    )).fetchall()

    conn.close()

    return render_template(
        "students.html",
        students=students
    )

if __name__ == "__main__":
    app.run(debug=True)