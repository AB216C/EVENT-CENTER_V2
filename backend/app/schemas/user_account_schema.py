"""
UserAccount Schema: Defines the validation and serialization rules for UserAccount data
Ensures incoming UserAccount information meets the required data formats and field constraints before database operations
"""

from marshmallow import Schema, fields, validate

#UserAccount Data Schema Definition

class User_AccountSchema(Schema):
    #UserAccount Primary Key: Created by database but excluded during input validations
    user_account_id=fields.UUID(dump_only=True)

    #Customer Foreign kEY: Creating relationship with Customer table
    customer_id=fields.UUID(allow_none=True)

    #Employee Foreign kEY: Creating relationship with Employee table
    employee_id=fields.UUID(allow_none=True)

    #UserAccount username validation
    username = fields.String(
        required=True, 
        validate= validate.Length(min=1,max=100)
    )

    #UserAccount password validation
    password = fields.String(
        required=True, 
        load_only=True,
        validate= validate.Length(min=8,max=255)
    )

    #UserAccount account status validation
    account_status= fields.String(
        required=True, 
        validate= validate.OneOf(["New","Active", "Closed"])
    )
    #UserAccount created at  validation
    created_at=fields.DateTime(dump_only=True)

# Single UserAccount Schema
user_account_schema = User_AccountSchema()

#Multiple UserAccounts schema
user_accounts_schema = User_AccountSchema(many=True)