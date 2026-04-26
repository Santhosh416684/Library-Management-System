# app.py

from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
from config import Config

app = Flask(__name__)
app.secret_key = Config.SECRET_KEY

# ---------------- DATABASE CONNECTION ----------------
def get_db_connection():
    return mysql.connector.connect(
        host=Config.DB_HOST,
        user=Config.DB_USER,
        password=Config.DB_PASSWORD,
        database=Config.DB_NAME
    )

# ---------------- LOGIN ----------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM admin WHERE username=%s AND password=%s",
            (username, password)
        )
        admin = cursor.fetchone()

        cursor.close()
        db.close()

        if admin:
            session['admin'] = admin['username']
            return redirect(url_for('dashboard'))
        else:
            return "Invalid Credentials"

    return render_template("login.html")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if 'admin' not in session:
        return redirect(url_for('login'))
    return render_template("dashboard.html")


# ================= PATIENT CRUD =================

@app.route("/patients")
def patients():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patient")
    patients = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("patients.html", patients=patients)


@app.route("/add_patient", methods=["GET", "POST"])
def add_patient():
    if request.method == "POST":
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        disease = request.form['disease']

        db = get_db_connection()
        cursor = db.cursor()

        cursor.execute(
            "INSERT INTO patient (name, age, gender, disease) VALUES (%s, %s, %s, %s)",
            (name, age, gender, disease)
        )
        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for('patients'))

    return render_template("add_patient.html")


@app.route("/edit_patient/<int:id>", methods=["GET", "POST"])
def edit_patient(id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        name = request.form['name']
        age = request.form['age']
        gender = request.form['gender']
        disease = request.form['disease']

        cursor.execute(
            "UPDATE patient SET name=%s, age=%s, gender=%s, disease=%s WHERE id=%s",
            (name, age, gender, disease, id)
        )
        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for('patients'))

    cursor.execute("SELECT * FROM patient WHERE id=%s", (id,))
    patient = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template("edit_patient.html", patient=patient)


@app.route("/delete_patient/<int:id>")
def delete_patient(id):
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("DELETE FROM patient WHERE id=%s", (id,))
    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for('patients'))


# ================= DOCTOR CRUD =================

@app.route("/doctors")
def doctors():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM doctor")
    doctors = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("doctors.html", doctors=doctors)


@app.route("/add_doctor", methods=["GET", "POST"])
def add_doctor():
    if request.method == "POST":
        name = request.form['name']
        specialization = request.form['specialization']
        phone = request.form['phone']

        db = get_db_connection()
        cursor = db.cursor()

        cursor.execute(
            "INSERT INTO doctor (name, specialization, phone) VALUES (%s, %s, %s)",
            (name, specialization, phone)
        )
        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for('doctors'))

    return render_template("add_doctor.html")


@app.route("/edit_doctor/<int:id>", methods=["GET", "POST"])
def edit_doctor(id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    if request.method == "POST":
        name = request.form['name']
        specialization = request.form['specialization']
        phone = request.form['phone']

        cursor.execute(
            "UPDATE doctor SET name=%s, specialization=%s, phone=%s WHERE id=%s",
            (name, specialization, phone, id)
        )
        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for('doctors'))

    cursor.execute("SELECT * FROM doctor WHERE id=%s", (id,))
    doctor = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template("edit_doctor.html", doctor=doctor)


@app.route("/delete_doctor/<int:id>")
def delete_doctor(id):
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("DELETE FROM doctor WHERE id=%s", (id,))
    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for('doctors'))


# ================= APPOINTMENT =================
@app.route("/appointments")
def appointments():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT appointment.id,
               patient.name AS patient,
               doctor.name AS doctor,
               appointment.date
        FROM appointment
        JOIN patient ON patient.id = appointment.patient_id
        JOIN doctor ON doctor.id = appointment.doctor_id
    """)

    data = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("appointments.html", data=data)


@app.route("/add_appointment", methods=["GET", "POST"])
def add_appointment():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patient")
    patients = cursor.fetchall()

    cursor.execute("SELECT * FROM doctor")
    doctors = cursor.fetchall()

    if request.method == "POST":
        patient_id = request.form['patient']
        doctor_id = request.form['doctor']
        date = request.form['date']

        cursor.execute(
            "INSERT INTO appointment (patient_id, doctor_id, date) VALUES (%s, %s, %s)",
            (patient_id, doctor_id, date)
        )
        db.commit()

        cursor.close()
        db.close()

        return redirect(url_for('appointments'))

    cursor.close()
    db.close()

    return render_template("add_appointment.html", patients=patients, doctors=doctors)


@app.route("/edit_appointment/<int:id>", methods=["GET", "POST"])
def edit_appointment(id):
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patient")
    patients = cursor.fetchall()

    cursor.execute("SELECT * FROM doctor")
    doctors = cursor.fetchall()

    if request.method == "POST":
        cursor.execute("""
            UPDATE appointment 
            SET patient_id=%s, doctor_id=%s, date=%s
            WHERE id=%s
        """, (request.form['patient'], request.form['doctor'], request.form['date'], id))
        
        db.commit()
        cursor.close()
        db.close()
        return redirect(url_for('appointments'))

    cursor.execute("SELECT * FROM appointment WHERE id=%s", (id,))
    appointment = cursor.fetchone()

    cursor.close()
    db.close()

    return render_template("edit_appointment.html",
                           appointment=appointment,
                           patients=patients,
                           doctors=doctors)

#delete appoinments
@app.route("/delete_appointment/<int:id>")
def delete_appointment(id):
    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute("DELETE FROM appointment WHERE id=%s", (id,))
    db.commit()

    cursor.close()
    db.close()

    return redirect(url_for('appointments'))
# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop('admin', None)
    return redirect(url_for('login'))


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)