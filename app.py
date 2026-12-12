
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

students = [
    {"id": 1, "name": "Nisha", "course": "CSE"},
    {"id": 2, "name": "Rahul", "course": "ECE"}
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/students")
def get_students():
    return jsonify(students)

@app.route("/add", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data or not data.get("name") or not data.get("course"):
        return jsonify({"error": "Name and course are required"}), 400

    student = {
        "id": len(students) + 1,
        "name": data["name"],
        "course": data["course"]
    }

    students.append(student)
    return jsonify(student), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
