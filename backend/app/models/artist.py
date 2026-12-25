"""
Artit Model: Defines the artist table, its attributes, primary key, and relationships

"""
import uuid

from sqlalchemy.dialects.postgresql import UUID
from app.extensions import db

#Artist Table Definition
class Artist(db.Model):
    __tablename__ = 'artist'

    #Primary Key: Uniquely identify each artist using UUID
    artist_id = db.Column(
        "artistid",UUID(as_uuid=True),primary_key=True,default=uuid.uuid4
    )

    #Artist personal information
    name = db.Column(
        "name",db.String(100), nullable=False
    )
    phone = db.Column(
        "phone",db.String(25),nullable=False
    )

    email = db.Column(
        "email",db.String(250),nullable=False, unique=True
    )

    address = db.Column(
        "address",db.String(150),nullable=False
    )

    summary_bio = db.Column(
        "summary_bio", db.TEXT
    )

    image_url = db.Column(
        "image_url",db.String(500), nullable=False
    )


    #RELATIONSHIPS-Artist with other tables
    songs = db.relationship(
        "Song",
        back_populates="artist",
        cascade="all, delete-orphan"    #Deleting an artist will delete their associated songs
    )

    events = db.relationship(
        "Event",
        back_populates="artist",
        cascade="all, delete-orphan"    #Deleting an artist will delete their associated events
    )

