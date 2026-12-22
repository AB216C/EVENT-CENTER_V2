"""
Employee Schema: Defines the validation and serialization rules for Employee data
Ensures incoming Employee information meets the required data formats and field constraints before database operations
"""

from marshmallow import Schema, fields, validate

#Employee Data Schema Definition

class EmployeeSchema(Schema):
    #Employee Primary Key: Created by database but excluded during input validations
    employee_id=fields.UUID(dump_only=True)

    #Department Foreign kEY: Creating relationship with Department table
    department_id=fields.UUID(required=True)

    #Employee name validation
    name = fields.String(
        required=True, 
        validate= validate.Length(min=1,max=100)
    )

    #Employee phone validation
    phone = fields.String(
        required=True,
        validate=validate.Length(max=25)
    )

    #Employee email validation
    email=fields.Email(
        required=True,
        validate=validate.Length(max=100)
    )
    #Employee Address Validation
    address=fields.String(
        required=True,
        validate=validate.Length(max=150)
    )

# Single Employee Schema
employee_schema = EmployeeSchema()

#Multiple Employees schema
employees_schema = EmployeeSchema(many=True)

