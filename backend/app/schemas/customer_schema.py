"""
Customer Schema: Defines the validation and serialization rules for Customer data
Ensures incoming Customer information meets the required data formats and field constraints before database operations
"""

from marshmallow import Schema, fields, validate

#Customer Data Schema Definition

class CustomerSchema(Schema):
    #Customer Primary Key: Created by database but excluded during input validations
    customer_id=fields.UUID(dump_only=True)

    #Customer name validation
    name = fields.String(
        required=True, 
        validate= validate.Length(min=1,max=100)
    )

    #Customer phone validation
    phone = fields.String(
        required=True,
        validate=validate.Length(max=25)
    )

    #Customer email validation
    email=fields.Email(
        required=True,
        validate=validate.Length(max=100)
    )
    #Customer Address Validation
    address=fields.String(
        required=True,
        validate=validate.Length(max=150)
    )

    #Customer Biography
    summary_bio=fields.String(
        required=False,
        allow_none=True
    )

#Single Customer Schema
customer_schema = CustomerSchema()

#Multiple Customers schema
customers_schema = CustomerSchema(many=True)

