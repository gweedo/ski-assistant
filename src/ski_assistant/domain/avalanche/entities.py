from dataclasses import dataclass
from datetime import date
from enum import IntEnum
from uuid import UUID


class RiskLevel(IntEnum):
    LOW = 1
    LIMITED = 2
    CONSIDERABLE = 3
    HIGH = 4
    VERY_HIGH = 5


@dataclass
class AvalancheProblem:
    problem_type: str       # e.g. "wind_slab", "persistent_weak_layer"
    aspects: list[str]
    elevation_min_m: int | None
    elevation_max_m: int | None
    danger_rating: RiskLevel


@dataclass
class Bulletin:
    id: UUID
    zone_id: str
    zone_name: str
    valid_from: date
    valid_until: date
    risk_level: RiskLevel
    risk_level_high_alpine: RiskLevel | None
    problems: list[AvalancheProblem]
    advice: str
    source_url: str | None = None
