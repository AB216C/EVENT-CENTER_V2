"""
song Service: Handles database operations for song records
Provide functions for retrieving, creaing, updating, and deleting songs using SQLAlchemy
"""

from app.extensions import db
from app.models.song import Song

#Retrieve all song records

def get_all_songs():
    return Song.query.order_by(Song.song_title).all() #Sort songs titles alphabetically

#Retrieve a specific song by id
def get_song_by_id(song_id):
    return db.session.get(Song,song_id)

#Create a new song record
def create_song(data):
    song = Song(**data)

    db.session.add(song)
    db.session.commit()

    return song

#Update an existing song record

def update_song(song_id, data):
    song = get_song_by_id(song_id)

    if song is None:
        return None
    #Update only the song attributes or changes that were supplied in the request
    for key, value in data.items():
        setattr(song,key,value)

    db.session.commit()
    return song

#Delete an existing song record
def delete_song(song_id):
    song = get_song_by_id(song_id)

    if song is None:
        return False

    db.session.delete(song)
    db.session.commit()

    return True