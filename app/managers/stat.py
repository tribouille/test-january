from app.database.stat import Stat

UNWANTED_WORD = ["eat", "transform", "drink", "heal", "die"]


class StatManager:
    def __init__(self):
        from .. import db

        self.session = db.session

    def create_stat(
        self, text: str, word_changed: int, letter_changed: int
    ) -> Stat | None:
        new_stat = Stat(
            text=text, word_changed=word_changed, letter_changed=letter_changed
        )
        self.session.add(new_stat)
        self.session.commit()
        return new_stat

    def get_stats(self) -> list[Stat]:
        return self.session.query(Stat).all()
