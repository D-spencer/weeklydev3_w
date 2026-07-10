
from flask import Flask, render_template, request, redirect, session, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "cims_secret_key"

DATABASE = "database.db"

# -----------------------------
# Initialize Database
# -----------------------------
def init_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS incidents(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        reporter_name TEXT NOT NULL,

        phone_number TEXT NOT NULL,

        incident_type TEXT NOT NULL,

        incident_location TEXT NOT NULL,

        priority TEXT NOT NULL,

        description TEXT NOT NULL,

        status TEXT DEFAULT 'Pending',

        date_reported TEXT

    )
    """)

    conn.commit()
    conn.close()

init_db()

# -----------------------------
# Public Pages
# -----------------------------

@app.route("/")
def home():
    return render_template("home.html")


@app.route("/services")
def services():
    return render_template("services.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/report", methods=["GET", "POST"])
def report():

    if request.method == "POST":

        reporter_name = request.form["reporter_name"]
        phone_number = request.form["phone_number"]
        incident_type = request.form["incident_type"]
        incident_location = request.form["incident_location"]
        priority = request.form["priority"]
        description = request.form["description"]

        conn = sqlite3.connect(DATABASE)

        conn.execute("""

        INSERT INTO incidents(

        reporter_name,

        phone_number,

        incident_type,

        incident_location,

        priority,

        description,

        date_reported

        )

        VALUES(?,?,?,?,?,?,?)

        """,(

            reporter_name,

            phone_number,

            incident_type,

            incident_location,

            priority,

            description,

            datetime.now().strftime("%d/%m/%Y")

        ))

        conn.commit()

        conn.close()

        flash("Incident Report Submitted Successfully!")

        return redirect("/report")

    return render_template("report.html")

# -----------------------------
# Admin Login
# -----------------------------

@app.route("/admin", methods=["GET","POST"])

def admin():

    if request.method == "POST":

        username = request.form["username"]

        password = request.form["password"]

        if username == "admin" and password == "12345":

            session["admin"] = True

            return redirect("/dashboard")

        else:

            flash("Invalid Username or Password")

    return render_template("admin_login.html")


# -----------------------------
# Dashboard
# -----------------------------

@app.route("/dashboard")

def dashboard():

    if "admin" not in session:

        return redirect("/admin")

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    total = conn.execute(
        "SELECT COUNT(*) FROM incidents"
    ).fetchone()[0]

    pending = conn.execute(
        "SELECT COUNT(*) FROM incidents WHERE status='Pending'"
    ).fetchone()[0]

    investigating = conn.execute(
        "SELECT COUNT(*) FROM incidents WHERE status='Investigating'"
    ).fetchone()[0]

    resolved = conn.execute(
        "SELECT COUNT(*) FROM incidents WHERE status='Resolved'"
    ).fetchone()[0]

    conn.close()

    return render_template(

        "dashboard.html",

        total=total,

        pending=pending,

        investigating=investigating,

        resolved=resolved

    )

# -----------------------------
# Manage Incidents
# -----------------------------

@app.route("/incidents")

def incidents():

    if "admin" not in session:

        return redirect("/admin")

    conn = sqlite3.connect(DATABASE)

    conn.row_factory = sqlite3.Row

    data = conn.execute("""

    SELECT *

    FROM incidents

    ORDER BY id DESC

    """).fetchall()

    conn.close()

    return render_template(

        "manage_incidents.html",

        incidents=data

    )

# -----------------------------
# Update Status
# -----------------------------

@app.route("/update/<int:id>/<status>")

def update(id, status):

    if "admin" not in session:

        return redirect("/admin")

    conn = sqlite3.connect(DATABASE)

    conn.execute(

        "UPDATE incidents SET status=? WHERE id=?",

        (status, id)

    )

    conn.commit()

    conn.close()

    return redirect("/incidents")

# -----------------------------
# Delete Incident
# -----------------------------

@app.route("/delete/<int:id>")

def delete(id):

    if "admin" not in session:

        return redirect("/admin")

    conn = sqlite3.connect(DATABASE)

    conn.execute(

        "DELETE FROM incidents WHERE id=?",

        (id,)

    )

    conn.commit()

    conn.close()

    return redirect("/incidents")

# -----------------------------
# Logout
# -----------------------------

@app.route("/logout")

def logout():

    session.clear()

    return redirect("/admin")

# -----------------------------
# Run App
# -----------------------------

if __name__ == "__main__":

    app.run(debug=True)
