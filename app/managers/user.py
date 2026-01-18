from app.database.user import User


class UserManager:
    def __init__(self):
        from .. import db

        self.session = db.session

    def get_user(self, email: str, password: str) -> User | None:
        return (
            self.session.query(User).filter_by(email=email, password=password).first()
        )

    def get_user_by_email(self, email: str) -> User | None:
        return self.session.query(User).filter_by(email=email).first()
