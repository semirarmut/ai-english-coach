from abc import ABC, abstractmethod


class AIProvider(ABC):
    @abstractmethod
    async def explain_word(self, word: str, level: str) -> dict:
        """Return an AI explanation for a word."""
        pass