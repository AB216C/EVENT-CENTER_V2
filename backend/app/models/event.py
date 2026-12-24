"""
Event Model: Defines the event table, its attributes, primary key, and relationships

"""
import uuid

from sqlalchemy.dialects.postgresql import UUID
from app.extensions import db

#Event Table Definition
class Event(db.Model):
    __tablename__ = 'event'

    #Primary Key: Uniquely identify each event using UUID
    event_id = db.Column(
        "eventid",
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    #Foreign Key: Uniquely identify each event using UUID
    artist_id = db.Column(
        "artistid",
        UUID(as_uuid=True),
        db.ForeignKey("artist.artistid"),
        nullable=False
    )

    #Event personal information
    event_title = db.Column(
        "event_title",
        db.String(100),
        nullable=False
    )
    performance_date = db.Column(
        "performance_date",
        db.Date,
        nullable=False
    )

    event_status = db.Column(
        "event_status",
        db.String(100),
        nullable=False,
        default="Scheduled"
    )

    artist = db.relationship(
        "Artist",
        back_populates="events",
    )