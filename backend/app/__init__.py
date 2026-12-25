"""
Application Main Factory
Creates and configures the Flask Application and initializes database connectivity, enables cross-orgin requests, and registers API routes

"""
import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

#Import the shared SQLAlchemy database instance
from app.extensions import db

# From flask_cors import CORS
#Import artist, Department model so SQLAlchemy registers them with the database metadata

from app.models.artist import Artist
from app.models.department import Department
from app.models.customer import Customer
from app.models.employee import Employee
from app.models.user_account import User_Account
from app.models.song import Song
from app.models.event import Event

load_dotenv()               #Loads variables from .env file

def create_app():
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")       #Retrieves my PostgreSQL connection URL
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    #Allow the local fronend served by Live Server to call this API
    CORS(app, origins=["http://127.0.0.1:5500"])
    db.init_app(app)

    from app.routes.artist_routes import artist_bp
    app.register_blueprint(artist_bp)

    from app.routes.department_routes import department_bp
    app.register_blueprint(department_bp)

    from app.routes.customer_routes import customer_bp
    app.register_blueprint(customer_bp)

    from app.routes.employee_routes import employee_bp
    app.register_blueprint(employee_bp)

    from app.routes.user_account_routes import user_account_bp
    app.register_blueprint(user_account_bp)

    from app.routes.song_routes import song_bp
    app.register_blueprint(song_bp)

    from app.routes.event_routes import event_bp
    app.register_blueprint(event_bp)

    return app



