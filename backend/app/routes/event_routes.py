"""
Event routes: Defines the REST API endpoints for managing event records
Supports retrieving, registering,updating, and deleting events
"""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.schemas.event_schema import(
    event_schema,
    events_schema
)

from app.services import event_service

#event API Blueprint Configuration
event_bp = Blueprint("events", __name__, url_prefix="/api/events")

#Retrieve all events records
@event_bp.route("/",methods=["GET"])
def get_events():
    events = event_service.get_all_events()
    return jsonify(events_schema.dump(events)),200

#Retrieve a specific event by id
@event_bp.route("/<uuid:event_id>",methods=["GET"])
def get_event(event_id):
    event=event_service.get_event_by_id(event_id)

    if event is None:
        return jsonify({"Error":"Event not found"}),404
    return jsonify(event_schema.dump(event)),200

#Register a new event
@event_bp.route("/",methods=["POST"])
def create_event():
    try:
        #Data validation before creating a record
        data = event_schema.load(request.get_json())
        event = event_service.create_event(data)

        return jsonify(event_schema.dump(event)),201
    except ValidationError as error:
        return jsonify({"Errors":error.messages}),400

#Update an existing event
@event_bp.route("/<uuid:event_id>", methods=["PATCH"])
def update_event(event_id):
    try:
        data = request.get_json()

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide event information to update"}),400

        #Validate only supplied fields
        data = event_schema.load(data,partial=True)

        #Validate event record
        event = event_service.update_event(event_id,data)

        if event is None:
            return jsonify({"Error": "Event not found"}),404
        return jsonify(event_schema.dump(event)),200

    except ValidationError as error:
        return jsonify({"errors":error.messages}),400

#Delete an existing event
@event_bp.route("/<uuid:event_id>", methods=["DELETE"])
def delete_event(event_id):
    deleted=event_service.delete_event(event_id)

    if not deleted:
        return jsonify({"Error":"Event not found"}),404
    else:
        return jsonify({"Message": "Event deleted successfully"}),200

    

