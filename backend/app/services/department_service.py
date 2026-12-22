"""
Department Service: Handles database operations for department records
Provide functions for retrieving, creaing, updating, and deleting departments using SQLAlchemy
"""

from app.extensions import db
from app.models.department import Department

#Retrieve all department records

def get_all_departments():
    return Department.query.order_by(Department.name).all() #Sort departments names alphabetically

#Retrieve a specific department by id
def get_department_by_id(department_id):
    return db.session.get(Department,department_id)

#Create a new department record
def create_department(data):
    department = Department(**data)

    db.session.add(department)
    db.session.commit()

    return department

#Update an existing department record

def update_department(department_id, data):
    department = get_department_by_id(department_id)

    if department is None:
        return None
    #Update only the department attributes or changes that were supplied in the request
    for key, value in data.items():
        setattr(department,key,value)

    db.session.commit()
    return department

#Delete an existing department record
def delete_department(department_id):
    department = get_department_by_id(department_id)

    if department is None:
        return False

    db.session.delete(department)
    db.session.commit()

    return True


