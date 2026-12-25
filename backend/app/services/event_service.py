"""
Event Service: Handles database operations for event records
Provide functions for retrieving, creaing, updating, and deleting events using SQLAlchemy
"""

from app.extensions import db
from app.models.event import Event

#Retrieve all event records

def get_all_events():
    return Event.query.order_by(Event.performance_date.asc()).all() #Sort events names alphabetically

#Retrieve a specific event by id
def get_event_by_id(event_id):
    return db.session.get(Event,event_id)

#Create a new event record
def create_event(data):
    event = Event(**data)

    db.session.add(event)
    db.session.commit()

    return event

#Update an existing event record

def update_event(event_id, data):
    event = get_event_by_id(event_id)

    if event is None:
        return None
    #Update only the event attributes or changes that were supplied in the request
    for key, value in data.items():
        setattr(event,key,value)

    db.session.commit()
    return event

#Delete an existing event record
def delete_event(event_id):
    event = get_event_by_id(event_id)

    if event is None:
        return False

    db.session.delete(event)
    db.session.commit()

    return True