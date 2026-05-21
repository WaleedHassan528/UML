from datetime import date
from flask import Flask, jsonify, request
from config import Config
from models import db, Employee, Attendance

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "attendance-microservice"})

@app.route("/api/employees", methods=["GET"])
def list_employees():
    employees = Employee.query.order_by(Employee.first_name).all()
    return jsonify([
        {"id": e.id, "emp_code": e.emp_code, "full_name": e.full_name, "email": e.email}
        for e in employees
    ])

@app.route("/api/employees/<int:employee_id>/attendance", methods=["GET"])
def employee_attendance(employee_id):
    employee = Employee.query.get(employee_id)
    if not employee:
        return jsonify({"error": "Employee not found."}), 404

    records = [
        {
            "id": r.id,
            "date": str(r.date),
            "check_in": r.check_in,
            "check_out": r.check_out,
            "status": r.status,
            "notes": r.notes,
        }
        for r in employee.attendance
    ]
    return jsonify({"employee": employee.full_name, "attendance": records})

@app.route("/api/attendance/mark", methods=["POST"])
def mark_attendance():
    data = request.get_json() or {}
    employee_id = data.get("employee_id")
    att_date = data.get("date")
    check_in = data.get("check_in", "")
    check_out = data.get("check_out", "")
    status = data.get("status", "present")
    notes = data.get("notes", "")

    if not employee_id or not att_date:
        return jsonify({"error": "employee_id and date are required."}), 400

    employee = Employee.query.get(employee_id)
    if not employee:
        return jsonify({"error": "Employee not found."}), 404

    try:
        parsed_date = date.fromisoformat(att_date)
    except ValueError:
        return jsonify({"error": "Invalid date format. Use YYYY-MM-DD."}), 400

    record = Attendance(
        employee_id=employee_id,
        date=parsed_date,
        check_in=check_in,
        check_out=check_out,
        status=status,
        notes=notes,
    )
    db.session.add(record)
    db.session.commit()

    return jsonify({"message": "Attendance recorded.", "attendance_id": record.id}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
