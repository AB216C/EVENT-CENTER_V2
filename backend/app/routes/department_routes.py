"""
Department routes: Defines the REST API endpoints for managing department records
Supports retrieving, registering,updating, and deleting departments
"""

from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.schemas.department_schema import(
    department_schema,
    departments_schema
)

from app.services import department_service

#department API Blueprint Configuration

department_bp = Blueprint("departments", __name__, url_prefix="/api/departments")

#Retrieve all departments records
@department_bp.route("/",methods=["GET"])
def get_departments():
    departments = department_service.get_all_departments()
    return jsonify(departments_schema.dump(departments)),200

#Retrieve a specific department by id
@department_bp.route("/<uuid:department_id>",methods=["GET"])
def get_department(department_id):
    department=department_service.get_department_by_id(department_id)

    if department is None:
        return jsonify({"Error":"Department not found"}),404
    return jsonify(department_schema.dump(department)),200

#Register a new department
@department_bp.route("/",methods=["POST"])
def create_department():
    try:
        #Data validation before creating a record
        data = department_schema.load(request.get_json())
        department = department_service.create_department(data)

        return jsonify(department_schema.dump(department)),201
    except ValidationError as error:
        return jsonify({"Errors":error.messages}),400

#Update an existing cdepartment
@department_bp.route("/<uuid:department_id>", methods=["PATCH"])
def update_department(department_id):
    try:
        data = request.get_json()

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide department information to update"}),400

        #Validate only supplied fields
        data = department_schema.load(data,partial=True)

        #Validate department record
        department = department_service.update_department(department_id,data)

        if department is None:
            return jsonify({"Error": "Department not found"}),404
        return jsonify(department_schema.dump(department)),200

    except ValidationError as error:
        return jsonify({"errors":error.messages}),400

#Delete an existing department
@department_bp.route("/<uuid:department_id>", methods=["DELETE"])
def delete_department(department_id):
    deleted=department_service.delete_department(department_id)

    if not deleted:
        return jsonify({"Error":"Department not found"}),404
    else:
        return jsonify({"Message": "Department deleted successfully"}),200

    

