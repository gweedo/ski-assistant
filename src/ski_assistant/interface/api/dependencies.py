from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from ski_assistant.application.avalanche.use_cases import GetCurrentBulletin
from ski_assistant.application.chat.use_cases import ProcessChatMessage
from ski_assistant.application.route.use_cases import GetRoute, SearchRoutes
from ski_assistant.application.weather.use_cases import GetForecastForLocation
from ski_assistant.application.chat.ports import AbstractLLMClient
from ski_assistant.infrastructure.ai.llm_client import AnthropicClient
from ski_assistant.infrastructure.db.session import get_session
from ski_assistant.infrastructure.repositories.route_repository import PostgresRouteRepository


# --- Repositories ---

def get_route_repo(session: AsyncSession = Depends(get_session)) -> PostgresRouteRepository:
    return PostgresRouteRepository(session)


# --- LLM ---

def get_llm_client() -> AbstractLLMClient:
    return AnthropicClient()


# --- Use cases ---

def get_search_routes(repo: PostgresRouteRepository = Depends(get_route_repo)) -> SearchRoutes:
    return SearchRoutes(route_repo=repo)


def get_route(repo: PostgresRouteRepository = Depends(get_route_repo)) -> GetRoute:
    return GetRoute(route_repo=repo)


def get_process_chat(llm: AbstractLLMClient = Depends(get_llm_client)) -> ProcessChatMessage:
    return ProcessChatMessage(llm_client=llm)
