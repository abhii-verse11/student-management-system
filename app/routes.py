from flask import Blueprint, flash, redirect, render_template, request, url_for
from mysql.connector import IntegrityError, Error
from app import db

bp = Blueprint("main", __name__)

def validate_student(form):
    name = form.get("name", "").strip()
    email = form.get("email", "").strip()
    course = form.get("course", "").strip()
    phone = form.get("phone", "").strip()
    year = form.get("year", "").strip()
    if not name or not email or not course or not year:
        return None, "Name, email, course and year are required."
    if len(name) > 100 or len(email) > 150 or len(course) > 100 or len(phone) > 20:
        return None, "One or more fields exceed the allowed length."
    if "@" not in email or "." not in email.split("@")[-1]:
        return None, "Please enter a valid email address."
    try:
        year_value = int(year)
        if year_value < 1 or year_value > 8:
            raise ValueError
    except ValueError:
        return None, "Year must be a number between 1 and 8."
    return {
        "name": name, "email": email, "course": course,
        "phone": phone, "year": year_value
    }, None

@bp.get("/")
def dashboard():
    try:
        stats = db.fetch_one("""
            SELECT COUNT(*) AS total,
                   COUNT(DISTINCT course) AS courses,
                   SUM(CASE WHEN year = 1 THEN 1 ELSE 0 END) AS first_year
            FROM students
        """) or {}
        recent = db.fetch_all("SELECT * FROM students ORDER BY created_at DESC LIMIT 5")
        return render_template("dashboard.html", stats=stats, recent=recent)
    except Error:
        flash("Could not connect to MySQL. Check your database setup and .env file.", "error")
        return render_template("dashboard.html", stats={}, recent=[])

@bp.get("/students")
def students():
    query = request.args.get("q", "").strip()
    try:
        if query:
            pattern = f"%{query}%"
            records = db.fetch_all(
                """SELECT * FROM students
                   WHERE CAST(id AS CHAR) LIKE %s OR name LIKE %s
                   OR email LIKE %s OR course LIKE %s
                   ORDER BY id DESC""",
                (pattern, pattern, pattern, pattern)
            )
        else:
            records = db.fetch_all("SELECT * FROM students ORDER BY id DESC")
        return render_template("students.html", students=records, query=query)
    except Error:
        flash("Could not load students. Check your MySQL connection.", "error")
        return render_template("students.html", students=[], query=query)

@bp.route("/students/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        student, error = validate_student(request.form)
        if error:
            flash(error, "error")
        else:
            try:
                db.execute(
                    """INSERT INTO students (name,email,course,year,phone)
                       VALUES (%s,%s,%s,%s,%s)""",
                    (student["name"], student["email"], student["course"],
                     student["year"], student["phone"])
                )
                flash("Student added successfully.", "success")
                return redirect(url_for("main.students"))
            except IntegrityError:
                flash("That email address is already registered.", "error")
            except Error:
                flash("Unable to save the student. Check the database connection.", "error")
    return render_template("student_form.html", student=None, page_title="Add Student")

@bp.route("/students/<int:student_id>/edit", methods=["GET", "POST"])
def edit_student(student_id):
    try:
        student_record = db.fetch_one("SELECT * FROM students WHERE id=%s", (student_id,))
    except Error:
        flash("Unable to connect to the database.", "error")
        return redirect(url_for("main.students"))
    if not student_record:
        flash("Student record not found.", "error")
        return redirect(url_for("main.students"))
    if request.method == "POST":
        student, error = validate_student(request.form)
        if error:
            flash(error, "error")
        else:
            try:
                db.execute(
                    """UPDATE students SET name=%s,email=%s,course=%s,year=%s,phone=%s
                       WHERE id=%s""",
                    (student["name"], student["email"], student["course"],
                     student["year"], student["phone"], student_id)
                )
                flash("Student updated successfully.", "success")
                return redirect(url_for("main.students"))
            except IntegrityError:
                flash("That email address is already registered to another student.", "error")
            except Error:
                flash("Unable to update the student.", "error")
    return render_template("student_form.html", student=student_record, page_title="Edit Student")

@bp.post("/students/<int:student_id>/delete")
def delete_student(student_id):
    try:
        db.execute("DELETE FROM students WHERE id=%s", (student_id,))
        flash("Student deleted.", "success")
    except Error:
        flash("Unable to delete the student.", "error")
    return redirect(url_for("main.students"))
