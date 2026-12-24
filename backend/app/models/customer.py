"""
Customer Model: Defines the customer table, its attributes, primary key, and relationships

"""
import uuid

from sqlalchemy.dialects.postgresql import UUID
from app.extensions import db

#customer Table Definition
class Customer(db.Model):
    __tablename__ = 'customer'

    #Primary Key: Uniquely identify each customer using UUID
    customer_id = db.Column(
        "customerid",UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    #customer personal information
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

    user_account = db.relationship(
        "User_Account",
        back_populates="customer",
        uselist=False
    )