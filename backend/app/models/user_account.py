"""
User_account Model: Defines the User_account table, its attributes, primary key, and relationships

"""
import uuid

from sqlalchemy.dialects.postgresql import UUID
from app.extensions import db

#User_account Table Definition
class User_Account(db.Model):
    __tablename__ = "user_account"

    #Primary Key: Uniquely identify each User_account using UUID
    user_account_id = db.Column(
        "accountid",
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    #Foreign Key: Uniquely identify each customer using UUID
    customer_id = db.Column(
        "customerid",
        UUID(as_uuid=True),
        db.ForeignKey("customer.customerid"),
        nullable=True,
        unique=True
    )

    #Foreign Key: Uniquely identify each employee using UUID
    employee_id = db.Column(
        "employeeid",
        UUID(as_uuid=True),
        db.ForeignKey("employee.employeeid"),
        nullable=True,
        unique=True
    )

    #User_account personal information
    username = db.Column(
        "username",
        db.String(100),
        nullable=False, 
        unique=True
    )
    password_hash = db.Column(
        "password_hash",db.String(255),
        nullable=False
    )

    account_status = db.Column(
        "account_status",
        db.String(50),
        nullable=False,
    )

    created_at=db.Column(
        "created_at",
        db.DateTime,
        nullable=False,
        server_default=db.func.current_timestamp()
    )

    #Ensure the account belongs to either customer or employee
    __table_args__=(
        db.CheckConstraint(
                """
        (customerid IS NOT NULL AND employeeid IS NULL)
        OR 
        (customerid IS NULL AND employeeid IS NOT NULL)

        """,
        name="check_user_account_owner"
        ),
    )
    customer = db.relationship(
        "Customer",
        back_populates="user_account"
    )

    employee = db.relationship(
        "Employee",
        back_populates="user_account"
    )

