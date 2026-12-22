"""
employee routes: Defines the REST API endpoints for managing employee records
Supports retrieving, registering,updating, and deleting employees
"""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.schemas.employee_schema import(
    employee_schema,
    employees_schema
)

from app.services import employee_service

#employee API Blueprint Configuration
employee_bp = Blueprint("employees", __name__, url_prefix="/api/employees")

#Retrieve all employees records
@employee_bp.route("/",methods=["GET"])
def get_employees():
    employees = employee_service.get_all_employees()
    return jsonify(employees_schema.dump(employees)),200

#Retrieve a specific employee by id
@employee_bp.route("/<uuid:employee_id>",methods=["GET"])
def get_employee(employee_id):
    employee=employee_service.get_employee_by_id(employee_id)

    if employee is None:
        return jsonify({"Error":"Employee not found"}),404
    return jsonify(employee_schema.dump(employee)),200

#Register a new employee
@employee_bp.route("/",methods=["POST"])
def create_employee():
    try:
        #Data validation before creating a record
        data = employee_schema.load(request.get_json())
        employee = employee_service.create_employee(data)

        return jsonify(employee_schema.dump(employee)),201
    except ValidationError as error:
        return jsonify({"Errors":error.messages}),400

#Update an existing cemployee
@employee_bp.route("/<uuid:employee_id>", methods=["PATCH"])
def update_employee(employee_id):
    try:
        data = request.get_json()

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide employee information to update"}),400

        #Validate only supplied fields
        data = employee_schema.load(data,partial=True)

        #Validate employee record
        employee = employee_service.update_employee(employee_id,data)

        if employee is None:
            return jsonify({"Error": "Employee not found"}),404
        return jsonify(employee_schema.dump(employee)),200

    except ValidationError as error:
        return jsonify({"errors":error.messages}),400

#Delete an existing employee
@employee_bp.route("/<uuid:employee_id>", methods=["DELETE"])
def delete_employee(employee_id):
    deleted=employee_service.delete_employee(employee_id)

    if not deleted:
        return jsonify({"Error":"Employee not found"}),404
    else:
        return jsonify({"Message": "Employee deleted successfully"}),200

    

