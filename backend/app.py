from flask import Flask, request, jsonify, render_template
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="127.0.0.1",
    port=3306,
    user="root",
    password="password",
    database="hospital_db"
)

cursor = db.cursor(dictionary=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/doctors", methods=["GET"])
def get_doctors():
    specialization = request.args.get("type")

    if specialization:
        cursor.execute("SELECT * FROM doctors WHERE specialization=%s", (specialization,))
    else:
        cursor.execute("SELECT * FROM doctors")

    return jsonify(cursor.fetchall())

@app.route("/services", methods=["GET"])
def get_services():
    cursor.execute("SELECT * FROM services")
    return jsonify(cursor.fetchall())

@app.route("/book_appointment", methods=["POST"])
def book_appointment():
    data = request.json

    name = data.get("name")
    doctor = data.get("doctor")
    location = data.get("location")
    date = data.get("date")

    cursor.execute(
        """
        INSERT INTO appointments (name, doctor, location, date)
        VALUES (%s, %s, %s, %s)
        """,
        (name, doctor, location, date)
    )

    db.commit()

    return jsonify({"message": "Appointment booked successfully"})


if __name__ == "__main__":
    app.run(debug=True)
