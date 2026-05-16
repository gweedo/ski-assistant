from dataclasses import dataclass, field
from uuid import UUID

from ski_assistant.domain.route.value_objects import Aspect, Coordinates, Difficulty, Gradient


@dataclass
class Slope:
    name: str
    aspect: Aspect
    gradient: Gradient
    start: Coordinates
    end: Coordinates


@dataclass
class Route:
    id: UUID
    name: str
    description: str
    difficulty: Difficulty
    slopes: list[Slope] = field(default_factory=list)
    waypoints: list[Coordinates] = field(default_factory=list)
    elevation_gain_m: float = 0.0
    distance_km: float = 0.0
    cai_code: str | None = None

    @property
    def max_gradient(self) -> float | None:
        if not self.slopes:
            return None
        return max(s.gradient.max_degrees for s in self.slopes)
