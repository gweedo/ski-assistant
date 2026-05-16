from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ski_assistant.domain.route.entities import Route
from ski_assistant.domain.route.repository import AbstractRouteRepository
from ski_assistant.domain.route.value_objects import Difficulty
from ski_assistant.infrastructure.db.models import RouteModel


class PostgresRouteRepository(AbstractRouteRepository):
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_by_id(self, route_id: UUID) -> Route | None:
        result = await self._session.get(RouteModel, route_id)
        return self._to_domain(result) if result else None

    async def search(self, query: str, limit: int = 10) -> list[Route]:
        stmt = (
            select(RouteModel)
            .where(RouteModel.name.ilike(f"%{query}%"))
            .limit(limit)
        )
        result = await self._session.execute(stmt)
        return [self._to_domain(row) for row in result.scalars()]

    async def save(self, route: Route) -> Route:
        model = await self._session.get(RouteModel, route.id)
        if model is None:
            model = RouteModel(id=route.id)
            self._session.add(model)

        model.name = route.name
        model.description = route.description
        model.difficulty = route.difficulty.value
        model.elevation_gain_m = route.elevation_gain_m
        model.distance_km = route.distance_km
        model.cai_code = route.cai_code

        await self._session.flush()
        return route

    @staticmethod
    def _to_domain(model: RouteModel) -> Route:
        return Route(
            id=model.id,
            name=model.name,
            description=model.description,
            difficulty=Difficulty(model.difficulty),
            elevation_gain_m=model.elevation_gain_m,
            distance_km=model.distance_km,
            cai_code=model.cai_code,
        )
