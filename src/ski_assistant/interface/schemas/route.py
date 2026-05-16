from uuid import UUID

from pydantic import BaseModel

from ski_assistant.domain.route.value_objects import Difficulty


class RouteResponse(BaseModel):
    id: UUID
    name: str
    description: str
    difficulty: Difficulty
    elevation_gain_m: float
    distance_km: float
    cai_code: str | None

    model_config = {"from_attributes": True}


class RouteSearchResponse(BaseModel):
    results: list[RouteResponse]
    total: int
