
from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def connect():
    return sqlite3.connect("students.db")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["POST"])
def add():
    data = request.json
    con = connect()
    con.execute(
        "INSERT INTO students (name, roll, dept) VALUES (?, ?, ?)",
        (data["name"], data["roll"], data["dept"])
    )
    con.commit()
    con.close()
    return jsonify({"message": "Added"})

@app.route("/students")
def students():
    con = connect()
    rows = con.execute("SELECT * FROM students").fetchall()
    con.close()
    return jsonify([
        {"id": r[0], "name": r[1], "roll": r[2], "dept": r[3]}
        for r in rows
    ])

if __name__ == "__main__":
    con = connect()
    con.execute("""CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, roll TEXT, dept TEXT
    )""")
    con.commit()
    con.close()
    app.run(debug=True)
