import os
from flask import Flask
from dotenv import load_dotenv
from app.extensions import db

load_dotenv()               #Loads variables from .env file

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")       #Retrieves my PostgreSQL connection URL
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    db.init_app(app)
    return app



