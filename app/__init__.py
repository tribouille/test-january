import json

from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from flask_sqlalchemy import SQLAlchemy

from app.database.init import init_db

app: Flask | None = None
db: SQLAlchemy | None = None


def get_app() -> Flask | None:
    global app
    global db
    if app:
        return app

    app = Flask(__name__)
    app.config.from_file("../config.json", load=json.load)
    CORS(app, resources={r"/*": {"origins": "*"}})
    db = init_db(app)
    jwt = JWTManager(app)
    return app
