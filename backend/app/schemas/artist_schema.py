"""
Artist Schema: Defines the validation and serialization rules for Artist data
Ensures incoming artist information meets the required data formats and field constraints before database operations
"""

from marshmallow import Schema, fields, validate

#Artist Data Schema Definition

class ArtistSchema(Schema):
    #Artist Primary Key: Created by database but excluded during input validations
    artist_id=fields.UUID(dump_only=True)

    #Artist name validation
    name = fields.String(
        required=True, 
        validate= validate.Length(min=1,max=100)
    )

    #Artist phone validation
    phone = fields.String(
        required=True,
        validate=validate.Length(max=25)
    )

    #Artist email validation
    email=fields.Email(
        required=True,
        validate=validate.Length(max=250)
    )
    #Artist Address Validation
    address=fields.String(
        required=True,
        validate=validate.Length(max=150)
    )

    #Artist Biography
    summary_bio=fields.String(
        required=False,
        allow_none=True
    )
    #Artist image
    image_url=fields.String(
        required=True,
        validate=validate.Length(max=500)
    )

# Single artist Schema
artist_schema = ArtistSchema()

#Multiple artists schema
artists_schema = ArtistSchema(many=True)

