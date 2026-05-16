from dataclasses import dataclass

from ski_assistant.application.chat.ports import AbstractLLMClient


@dataclass
class ProcessChatMessage:
    """
    Orchestrates a single chat turn.
    Will grow to include tool use, RAG context injection, etc.
    """
    llm_client: AbstractLLMClient

    async def execute(self, message: str, history: list[dict]) -> str:
        return await self.llm_client.chat(message=message, history=history)
