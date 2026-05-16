from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from uuid import UUID


class AlertLevel(str, Enum):
    GREEN = "green"
    YELLOW = "yellow"
    ORANGE = "orange"
    RED = "red"


@dataclass
class HourlyForecast:
    time: datetime
    temperature_c: float
    wind_speed_kmh: float
    wind_direction: str
    precipitation_mm: float
    snowfall_cm: float
    cloud_cover_pct: int


@dataclass
class Forecast:
    id: UUID
    location_name: str
    latitude: float
    longitude: float
    elevation_m: int
    generated_at: datetime
    alert_level: AlertLevel
    hourly: list[HourlyForecast]
    summary: str
    source: str
