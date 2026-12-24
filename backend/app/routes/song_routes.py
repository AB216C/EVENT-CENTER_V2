"""
Song routes: Defines the REST API endpoints for managing song records
Supports retrieving, registering,updating, and deleting songs
"""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError

from app.schemas.song_schema import(
    song_schema,
    songs_schema
)

from app.services import song_service

#song API Blueprint Configuration
song_bp = Blueprint("songs", __name__, url_prefix="/api/songs")

#Retrieve all songs records
@song_bp.route("/",methods=["GET"])
def get_songs():
    songs = song_service.get_all_songs()
    return jsonify(songs_schema.dump(songs)),200

#Retrieve a specific song by id
@song_bp.route("/<uuid:song_id>",methods=["GET"])
def get_song(song_id):
    song=song_service.get_song_by_id(song_id)

    if song is None:
        return jsonify({"Error":"Song not found"}),404
    return jsonify(song_schema.dump(song)),200

#Register a new song
@song_bp.route("/",methods=["POST"])
def create_song():
    try:
        #Data validation before creating a record
        data = song_schema.load(request.get_json())
        song = song_service.create_song(data)

        return jsonify(song_schema.dump(song)),201
    except ValidationError as error:
        return jsonify({"Errors":error.messages}),400

#Update an existing song
@song_bp.route("/<uuid:song_id>", methods=["PATCH"])
def update_song(song_id):
    try:
        data = request.get_json()

        if not isinstance(data, dict) or not data:
            return jsonify({"Error":"Provide Song information to update"}),400

        #Validate only supplied fields
        data = song_schema.load(data,partial=True)

        #Validate song record
        song = song_service.update_song(song_id,data)

        if song is None:
            return jsonify({"Error": "Song not found"}),404
        return jsonify(song_schema.dump(song)),200

    except ValidationError as error:
        return jsonify({"errors":error.messages}),400

#Delete an existing song
@song_bp.route("/<uuid:song_id>", methods=["DELETE"])
def delete_song(song_id):
    deleted=song_service.delete_song(song_id)

    if not deleted:
        return jsonify({"Error":"Song not found"}),404
    else:
        return jsonify({"Message": "Song deleted successfully"}),200

    

