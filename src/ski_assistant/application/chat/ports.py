"""
Output ports for the chat context.
Abstractions that the application layer depends on — implemented in infrastructure.
"""
from abc import ABC, abstractmethod


class AbstractLLMClient(ABC):
    @abstractmethod
    async def chat(self, message: str, history: list[dict]) -> str: ...
