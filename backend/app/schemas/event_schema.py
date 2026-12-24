"""
Event Schema: Defines the validation and serialization rules for Event data
Ensures incoming Event information meets the required data formats and field constraints before database operations
"""

from marshmallow import Schema, fields, validate

#Event Data Schema Definition
class EventSchema(Schema):
    #Event Primary Key: Created by database but excluded during input validations
    event_id=fields.UUID(dump_only=True)

    #Artist Foreign kEY: Creating relationship with Department table
    artist_id=fields.UUID(required=True)

    #Event title validation
    event_title = fields.String(
        required=True, 
        validate= validate.Length(min=1,max=100)
    )

    #Performance date validation
    performance_date = fields.Date(required=True)

    #Event status validation
    event_status=fields.String(
        required=True,
        validate=validate.OneOf([
            "Pending",
            "Scheduled", 
            "Happening",
            "Completed",
            "Cancelled"]),
    )

# Single Event Schema
event_schema = EventSchema()

#Multiple Events schema
events_schema = EventSchema(many=True)