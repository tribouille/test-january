import sqlalchemy as db
from sqlalchemy.orm import sessionmaker

from app.database.init import Base


DATABASE_URL = "sqlite:///instance/test.db"
engine = db.create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

conn = engine.connect()

from app import database

Base.metadata.create_all(bind=engine)


def add_users():
    from app.database.user import User

    db = SessionLocal()
    try:
        user1 = User(username="alice", email="alice@example.com", password="pass1")
        user2 = User(username="Bob", email="bob@example.com", password="pass2")

        db.add_all([user1, user2])
        db.commit()
        print("Utilisateurs ajoutés avec succès !")
    except e as Exception:
        print(e)
    finally:
        db.close()


add_users()
