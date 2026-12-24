"""
user_account Service: Handles database operations for user_account records
Provide functions for retrieving, creaing, updating, and deleting user_accounts using SQLAlchemy
"""

from app.extensions import db
from app.models.user_account import User_Account

#Retrieve all user_account records

def get_all_user_accounts():
    return User_Account.query.order_by(User_Account.username).all() #Sort user_accounts names alphabetically

#Retrieve a specific user_account by id
def get_user_account_by_id(user_account_id):
    return db.session.get(User_Account,user_account_id)

#Create a new user_account record
def create_user_account(data):
    user_account = User_Account(**data)

    db.session.add(user_account)
    db.session.commit()

    return user_account

#Update an existing user_account record

def update_user_account(user_account_id, data):
    user_account = get_user_account_by_id(user_account_id)

    if user_account is None:
        return None
    #Update only the user_account attributes or changes that were supplied in the request
    for key, value in data.items():
        setattr(user_account,key,value)

    db.session.commit()
    return user_account

#Delete an existing user_account record
def delete_user_account(user_account_id):
    user_account = get_user_account_by_id(user_account_id)

    if user_account is None:
        return False

    db.session.delete(user_account)
    db.session.commit()

    return True