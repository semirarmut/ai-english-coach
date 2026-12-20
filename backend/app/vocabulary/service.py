from datetime import date

from app.vocabulary.repository import WordRepository
from app.schemas.word import WordResponse


class WordService:

    def __init__(self):
        self.repository = WordRepository()

    def get_today_word(self) -> WordResponse:
        words = self.repository.get_all()

        if not words:
            raise ValueError("No words available.")

        today = date.today()
        index = today.toordinal() % len(words)

        return words[index]