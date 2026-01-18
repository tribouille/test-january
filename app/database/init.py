from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


def init_db(app: Flask) -> SQLAlchemy | None:
    db = SQLAlchemy(model_class=Base)
    db.init_app(app)

    from app import database

    with app.app_context():
        db.create_all()

    return db
