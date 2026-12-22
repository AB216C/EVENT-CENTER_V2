"""
Employee Service: Handles database operations for employee records
Provide functions for retrieving, creaing, updating, and deleting employees using SQLAlchemy
"""

from app.extensions import db
from app.models.employee import Employee

#Retrieve all employee records

def get_all_employees():
    return Employee.query.order_by(Employee.name).all() #Sort employees names alphabetically

#Retrieve a specific employee by id
def get_employee_by_id(employee_id):
    return db.session.get(Employee,employee_id)

#Create a new employee record
def create_employee(data):
    employee = Employee(**data)

    db.session.add(employee)
    db.session.commit()

    return employee

#Update an existing employee record

def update_employee(employee_id, data):
    employee = get_employee_by_id(employee_id)

    if employee is None:
        return None
    #Update only the employee attributes or changes that were supplied in the request
    for key, value in data.items():
        setattr(employee,key,value)

    db.session.commit()
    return employee

#Delete an existing employee record
def delete_employee(employee_id):
    employee = get_employee_by_id(employee_id)

    if employee is None:
        return False

    db.session.delete(employee)
    db.session.commit()

    return True