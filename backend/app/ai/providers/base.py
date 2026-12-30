
from abc import ABC, abstractmethod


class AIProvider(ABC):

    @abstractmethod
    async def generate(self, prompt: str) -> dict[str, object]:
        """Send a prompt to the AI model and return structured data."""
        raise NotImplementedError
