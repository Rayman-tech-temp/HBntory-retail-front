## P
from database import db


class Employee(db.Model):
    __tablename__ = "employee"

    employee_id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("user.user_id"),
        unique=True,
        nullable=False
    )

    branch_id = db.Column(
        db.Integer,
        db.ForeignKey("branch.branch_id"),
        nullable=True
    )

    role = db.Column(
        db.String(20), 
        nullable=False
    )
