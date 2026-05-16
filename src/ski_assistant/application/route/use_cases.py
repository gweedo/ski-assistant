from dataclasses import dataclass
from uuid import UUID

from ski_assistant.domain.route.entities import Route
from ski_assistant.domain.route.repository import AbstractRouteRepository


@dataclass
class SearchRoutes:
    route_repo: AbstractRouteRepository

    async def execute(self, query: str, limit: int = 10) -> list[Route]:
        return await self.route_repo.search(query, limit=limit)


@dataclass
class GetRoute:
    route_repo: AbstractRouteRepository

    async def execute(self, route_id: UUID) -> Route:
        route = await self.route_repo.get_by_id(route_id)
        if route is None:
            raise ValueError(f"Route {route_id} not found")
        return route
