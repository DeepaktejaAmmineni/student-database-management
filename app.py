# Full application code will be generated across subsequent responses.
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from database import get_db_connection

app = Flask(__name__)
app.secret_key = "student_management_secret_key"


# ============================
# Home Page
# ============================

@app.route("/")
def home():
    return render_template("home.html")


# ============================
# About Page
# ============================

@app.route("/about")
def about():
    return render_template("about.html")


# ============================
# Login
# ============================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_db_connection()

        cursor = conn.cursor(dictionary=True)

        query = """
        SELECT * FROM users
        WHERE username=%s AND password=%s
        """

        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user:

            session["logged_in"] = True
            session["username"] = username

            flash("Login Successful!", "success")

            return redirect(url_for("dashboard"))

        else:

            flash("Invalid Username or Password", "danger")

            return redirect(url_for("login"))

    return render_template("login.html")


# ============================
# Dashboard
# ============================

@app.route("/dashboard")
def dashboard():

    if "logged_in" not in session:

        return redirect(url_for("login"))

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total FROM students")

    result = cursor.fetchone()

    total_students = result["total"]

    cursor.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        username=session["username"]
    )
# ============================
# View All Students
# ============================

@app.route("/students")
def students():

    if "logged_in" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM students ORDER BY id"

    cursor.execute(query)

    student_list = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "students.html",
        students=student_list
    )


# ============================
# Add Student
# ============================

@app.route("/add-student", methods=["GET", "POST"])
def add_student():

    if "logged_in" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        department = request.form["department"]
        email = request.form["email"]
        phone = request.form["phone"]

        conn = get_db_connection()

        cursor = conn.cursor()

        query = """
        INSERT INTO students
        (
            name,
            age,
            gender,
            department,
            email,
            phone
        )
        VALUES
        (
            %s,
            %s,
            %s,
            %s,
            %s,
            %s
        )
        """

        values = (
            name,
            age,
            gender,
            department,
            email,
            phone
        )

        cursor.execute(query, values)

        conn.commit()

        cursor.close()
        conn.close()

        flash("Student Added Successfully!", "success")

        return redirect(url_for("students"))

    return render_template("add_student.html")


# ============================
# Student Details
# ============================

@app.route("/student/<int:id>")
def student_details(id):

    if "logged_in" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM students WHERE id=%s"

    cursor.execute(query, (id,))

    student = cursor.fetchone()

    cursor.close()
    conn.close()

    if student is None:

        flash("Student Not Found!", "danger")

        return redirect(url_for("students"))

    return render_template(
        "edit_student.html",
        student=student
    )
# ============================
# Update Student
# ============================

@app.route("/edit-student/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    if "logged_in" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        gender = request.form["gender"]
        department = request.form["department"]
        email = request.form["email"]
        phone = request.form["phone"]

        update_query = """
        UPDATE students
        SET
            name=%s,
            age=%s,
            gender=%s,
            department=%s,
            email=%s,
            phone=%s
        WHERE id=%s
        """

        values = (
            name,
            age,
            gender,
            department,
            email,
            phone,
            id
        )

        cursor.execute(update_query, values)

        conn.commit()

        cursor.close()
        conn.close()

        flash("Student Updated Successfully!", "success")

        return redirect(url_for("students"))

    # GET Request
    select_query = "SELECT * FROM students WHERE id=%s"

    cursor.execute(select_query, (id,))

    student = cursor.fetchone()

    cursor.close()
    conn.close()

    if student is None:

        flash("Student Not Found!", "danger")

        return redirect(url_for("students"))

    return render_template(
        "edit_student.html",
        student=student
    )


# ============================
# Delete Student
# ============================

@app.route("/delete-student/<int:id>")
def delete_student(id):

    if "logged_in" not in session:
        return redirect(url_for("login"))

    conn = get_db_connection()

    cursor = conn.cursor()

    delete_query = """
    DELETE FROM students
    WHERE id=%s
    """

    cursor.execute(delete_query, (id,))

    conn.commit()

    cursor.close()
    conn.close()

    flash("Student Deleted Successfully!", "success")

    return redirect(url_for("students"))


# ============================
# Logout
# ============================

@app.route("/logout")
def logout():

    session.clear()

    flash("Logged Out Successfully!", "success")

    return redirect(url_for("home"))


# ============================
# Run Application
# ============================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )