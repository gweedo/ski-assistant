from abc import ABC, abstractmethod
from uuid import UUID

from ski_assistant.domain.route.entities import Route


class AbstractRouteRepository(ABC):
    @abstractmethod
    async def get_by_id(self, route_id: UUID) -> Route | None: ...

    @abstractmethod
    async def search(self, query: str, limit: int = 10) -> list[Route]: ...

    @abstractmethod
    async def save(self, route: Route) -> Route: ...
