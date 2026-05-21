from flask_sqlalchemy import SQLAlchemy

# Reuse the existing database schema for attendance and employees.
db = SQLAlchemy()

class Employee(db.Model):
    __tablename__ = "employees"

    id = db.Column(db.Integer, primary_key=True)
    emp_code = db.Column(db.String(20), unique=True, nullable=False)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    attendance = db.relationship("Attendance", back_populates="employee")

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

class Attendance(db.Model):
    __tablename__ = "attendance"

    id = db.Column(db.Integer, primary_key=True)
    employee_id = db.Column(db.Integer, db.ForeignKey("employees.id"), nullable=False)
    date = db.Column(db.Date, nullable=False)
    check_in = db.Column(db.String(10), default="")
    check_out = db.Column(db.String(10), default="")
    status = db.Column(db.String(20), default="present")
    notes = db.Column(db.Text, default="")

    employee = db.relationship("Employee", back_populates="attendance")
