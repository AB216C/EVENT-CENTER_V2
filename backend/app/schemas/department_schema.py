"""
Department Schema: Defines the validation and serialization rules for Department data
Ensures incoming department information meets the required data formats and field constraints before database operations
"""

from marshmallow import Schema, fields, validate

#Department Data Schema Definition

class DepartmentSchema(Schema):
    #Department Primary Key: Created by database but excluded during input validations
    department_id=fields.UUID(dump_only=True)

    #Department name validation
    name = fields.String(
        required=True, 
        validate= validate.Length(min=1,max=100)
    )

# Single Department Schema
department_schema = DepartmentSchema()

#Multiple Departments schema
departments_schema = DepartmentSchema(many=True)