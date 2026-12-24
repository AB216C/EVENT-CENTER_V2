"""
user_account routes: Defines the REST API endpoints for managing user_account records
Supports retrieving, registering,updating, and deleting user_accounts
"""

from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from werkzeug.security import generate_password_hash

from app.schemas.user_account_schema import(
    user_account_schema,
    user_accounts_schema
)

from app.services import user_account_service



#user_account API Blueprint Configuration

user_account_bp = Blueprint("user_accounts", __name__, url_prefix="/api/user_accounts")

#Retrieve all user_accounts records
@user_account_bp.route("/",methods=["GET"])
def get_user_accounts():
    user_accounts = user_account_service.get_all_user_accounts()
    return jsonify(user_accounts_schema.dump(user_accounts)),200

#Retrieve a specific user_account by id
@user_account_bp.route("/<uuid:user_account_id>",methods=["GET"])
def get_user_account(user_account_id):
    user_account=user_account_service.get_user_account_by_id(user_account_id)

    if user_account is None:
        return jsonify({"Error":"user_account not found"}),404
    return jsonify(user_account_schema.dump(user_account)),200

#Register a new user_account
@user_account_bp.route("/",methods=["POST"])
def create_user_account():
    try:
        #Data validation before creating a record
        data = request.get_json(silent=True)

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide user_account information"}),400

        
        data = user_account_schema.load(data)

        password_hash = generate_password_hash(data.pop("password"))
        data["password_hash"] = password_hash

        user_account = user_account_service.create_user_account(data)

        return jsonify(user_account_schema.dump(user_account)),201
    
    except ValidationError as error:
        return jsonify({"Errors":error.messages}),400


#Update an existing cuser_account
@user_account_bp.route("/<uuid:user_account_id>", methods=["PATCH"])
def update_user_account(user_account_id):
    try:
        data = request.get_json(silent=True)

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide user_account information to update"}),400

        #Validate only supplied fields
        data = user_account_schema.load(data,partial=True)

        #Validate user_account record
        user_account = user_account_service.update_user_account(user_account_id,data)

        if user_account is None:
            return jsonify({"Error": "user_account not found"}),404
        return jsonify(user_account_schema.dump(user_account)),200


    except ValidationError as error:
        return jsonify({"errors":error.messages}),400

#Delete an existing user_account
@user_account_bp.route("/<uuid:user_account_id>", methods=["DELETE"])
def delete_user_account(user_account_id):
    deleted=user_account_service.delete_user_account(user_account_id)

    if not deleted:
        return jsonify({"Error":"user_account not found"}),404
    else:
        return jsonify({"Message": "user_account deleted successfully"}),200

    

