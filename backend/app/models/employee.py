"""
Employee Model: Defines the employee table, its attributes, primary key, and relationships

"""
import uuid

from sqlalchemy.dialects.postgresql import UUID
from app.extensions import db

#employee Table Definition
class Employee(db.Model):
    __tablename__ = 'employee'

    #Primary Key: Uniquely identify each employee using UUID
    employee_id = db.Column(
        "employeeid",
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    #Froeign Key: Uniquely identify each employee using UUID
    department_id = db.Column(
        "departmentid",
        UUID(as_uuid=True),
        db.ForeignKey("department.departmentid"),
        nullable=False
    )

    #Employee personal information
    name = db.Column(
        "name",db.String(100), nullable=False
    )
    phone = db.Column(
        "phone",db.String(25),nullable=False
    )

    email = db.Column(
        "email",db.String(100),nullable=False, unique=True
    )

    address = db.Column(
        "address",db.String(150),nullable=False
    )

    department = db.relationship(
        "Department",
        back_populates="employees"
    )

    user_account = db.relationship(
        "User_Account",
        back_populates="employee",
        uselist=False
    )