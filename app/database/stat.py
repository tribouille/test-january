from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.init import Base


class Stat(Base):
    __tablename__ = "stats"

    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str]
    word_changed: Mapped[int]
    letter_changed: Mapped[int]
