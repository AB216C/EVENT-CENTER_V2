"""
Department Model: Defines the department table, its attributes, primary key, and relationships

"""
import uuid

from sqlalchemy.dialects.postgresql import UUID
from app.extensions import db

#department Table Definition
class Department(db.Model):
    __tablename__ = 'department'

    #Primary Key: Uniquely identify each department using UUID
    department_id = db.Column(
        "departmentid",
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    #department personal information
    name = db.Column(
        "department_name",
        db.String(100), 
        nullable=False,
        unique=True
    )

    employees = db.relationship(
        "Employee",
        back_populates="department"
    )