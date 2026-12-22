"""
Artist routes: Defines the REST API endpoints for managing artist records
Supports retrieving, registering,updating, and deleting artists
"""

from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.schemas.artist_schema import(
    artist_schema,
    artists_schema
)

from app.services import artist_service

#Artist API Blueprint Configuration

artist_bp = Blueprint("artists", __name__, url_prefix="/api/artists")

#Retrieve all artists records
@artist_bp.route("/",methods=["GET"])
def get_artists():
    artists = artist_service.get_all_artists()
    return jsonify(artists_schema.dump(artists)),200

#Retrieve a specific artist by id
@artist_bp.route("/<uuid:artist_id>",methods=["GET"])
def get_artist(artist_id):
    artist=artist_service.get_artist_by_id(artist_id)

    if artist is None:
        return jsonify({"Error":"Artist not found"}),404
    return jsonify(artist_schema.dump(artist)),200

#Register a new artist
@artist_bp.route("/",methods=["POST"])
def create_artist():
    try:
        #Data validation before creating a record
        data = artist_schema.load(request.get_json())
        artist = artist_service.create_artist(data)

        return jsonify(artist_schema.dump(artist)),201
    except ValidationError as error:
        return jsonify({"Errors":error.messages}),400


#Update an existing cartist
@artist_bp.route("/<uuid:artist_id>", methods=["PATCH"])
def update_artist(artist_id):
    try:
        data = request.get_json()

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide artist information to update"}),400

        #Validate only supplied fields
        data = artist_schema.load(data,partial=True)

        #Validate artist record
        artist = artist_service.update_artist(artist_id,data)

        if artist is None:
            return jsonify({"Error": "Artist not found"}),404
        return jsonify(artist_schema.dump(artist)),200


    except ValidationError as error:
        return jsonify({"errors":error.messages}),400

#Delete an existing artist
@artist_bp.route("/<uuid:artist_id>", methods=["DELETE"])
def delete_artist(artist_id):
    deleted=artist_service.delete_artist(artist_id)

    if not deleted:
        return jsonify({"Error":"Artist not found"}),404
    else:
        return jsonify({"Message": "Artist deleted successfully"}),200

    

