"""
song Model: Defines the song table, its attributes, primary key, and relationships

"""
import uuid

from sqlalchemy.dialects.postgresql import UUID
from app.extensions import db

#song Table Definition
class Song(db.Model):
    __tablename__ = 'song'

    #Primary Key: Uniquely identify each song using UUID
    song_id = db.Column(
        "songid",
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4
    )

    #Froeign Key: Uniquely identify each song using UUID
    artist_id = db.Column(
        "artistid",
        UUID(as_uuid=True),
        db.ForeignKey("artist.artistid"),
        nullable=False
    )

    #song personal information
    song_title = db.Column(
        "song_title",db.String(100), nullable=False
    )
    song_recognition = db.Column(
        "song_recognition",db.String(100),nullable=False
    )

    artist = db.relationship(
        "Artist",
        back_populates="songs"
    )
