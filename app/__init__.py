from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    # db configuration
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///friends.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # initialize db with app
    db.init_app(app)

    from app.models import friend, location, skill, hobby   

    return app
