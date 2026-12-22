"""
Customer routes: Defines the REST API endpoints for managing customer records
Supports retrieving, registering,updating, and deleting customers
"""

from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.schemas.customer_schema import(
    customer_schema,
    customers_schema
)

from app.services import customer_service

#customer API Blueprint Configuration
customer_bp = Blueprint("customers", __name__, url_prefix="/api/customers")

#Retrieve all customers records
@customer_bp.route("/",methods=["GET"])
def get_customers():
    customers = customer_service.get_all_customers()
    return jsonify(customers_schema.dump(customers)),200

#Retrieve a specific customer by id
@customer_bp.route("/<uuid:customer_id>",methods=["GET"])
def get_customer(customer_id):
    customer=customer_service.get_customer_by_id(customer_id)

    if customer is None:
        return jsonify({"Error":"Customer not found"}),404
    return jsonify(customer_schema.dump(customer)),200

#Register a new customer
@customer_bp.route("/",methods=["POST"])
def create_customer():
    try:
        #Data validation before creating a record
        data = customer_schema.load(request.get_json())
        customer = customer_service.create_customer(data)

        return jsonify(customer_schema.dump(customer)),201
    except ValidationError as error:
        return jsonify({"Errors":error.messages}),400

#Update an existing ccustomer
@customer_bp.route("/<uuid:customer_id>", methods=["PATCH"])
def update_customer(customer_id):
    try:
        data = request.get_json()

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide customer information to update"}),400

        #Validate only supplied fields
        data = customer_schema.load(data,partial=True)

        #Validate customer record
        customer = customer_service.update_customer(customer_id,data)

        if customer is None:
            return jsonify({"Error": "Customer not found"}),404
        return jsonify(customer_schema.dump(customer)),200

    except ValidationError as error:
        return jsonify({"errors":error.messages}),400

#Delete an existing customer
@customer_bp.route("/<uuid:customer_id>", methods=["DELETE"])
def delete_customer(customer_id):
    deleted=customer_service.delete_customer(customer_id)

    if not deleted:
        return jsonify({"Error":"Customer not found"}),404
    else:
        return jsonify({"Message": "Customer deleted successfully"}),200

    

