"""
Song Schema: Defines the validation and serialization rules for Song data
Ensures incoming Song information meets the required data formats and field constraints before database operations
"""

from marshmallow import Schema, fields, validate

#Song Data Schema Definition

class SongSchema(Schema):
    #Song Primary Key: Created by database but excluded during input validations
    song_id=fields.UUID(dump_only=True)

    #Artist Foreign kEY: Creating relationship with Artist table
    artist_id=fields.UUID(required=True)

    #Song title validation
    song_title = fields.String(
        required=True, 
        validate= validate.Length(min=1, max=100)
    )

    #Song recognition validation
    song_recognition = fields.String(
        required=True,
        validate=validate.Length(min=1, max=100)
    )


# Single Song Schema
song_schema = SongSchema()

#Multiple Songs schema
songs_schema = SongSchema(many=True)