import anthropic

from ski_assistant.application.chat.ports import AbstractLLMClient
from ski_assistant.config import settings


class AnthropicClient(AbstractLLMClient):
    def __init__(self) -> None:
        self._client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)

    async def chat(self, message: str, history: list[dict]) -> str:
        messages = [*history, {"role": "user", "content": message}]
        response = await self._client.messages.create(
            model=settings.llm_model,
            max_tokens=1024,
            system=(
                "You are a ski alpinism assistant. "
                "You help alpinists evaluate routes, assess avalanche risk, "
                "and plan mountain tours in Italy."
            ),
            messages=messages,
        )
        return response.content[0].text
