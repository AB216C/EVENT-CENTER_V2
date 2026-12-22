"""
Artist Service: Handles database operations for artist records
Provide functions for retrieving, creaing, updating, and deleting artists using SQLAlchemy
"""

from app.extensions import db
from app.models.artist import Artist

#Retrieve all artist records

def get_all_artists():
    return Artist.query.order_by(Artist.name).all() #Sort Artists names alphabetically

#Retrieve a specific artist by id
def get_artist_by_id(artist_id):
    return db.session.get(Artist,artist_id)

#Create a new Artist record
def create_artist(data):
    artist = Artist(**data)

    db.session.add(artist)
    db.session.commit()

    return artist

#Update an existing artist record

def update_artist(artist_id, data):
    artist = get_artist_by_id(artist_id)

    if artist is None:
        return None
    #Update only the artist attributes or changes that were supplied in the request
    for key, value in data.items():
        setattr(artist,key,value)

    db.session.commit()
    return artist

#Delete an existing artist record
def delete_artist(artist_id):
    artist = get_artist_by_id(artist_id)

    if artist is None:
        return False

    db.session.delete(artist)
    db.session.commit()

    return True


