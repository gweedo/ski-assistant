from dataclasses import dataclass
from enum import Enum


class Aspect(str, Enum):
    N = "N"
    NE = "NE"
    E = "E"
    SE = "SE"
    S = "S"
    SW = "SW"
    W = "W"
    NW = "NW"


class Difficulty(str, Enum):
    BS = "BS"   # Facile
    MS = "MS"   # Poco difficile
    OS = "OS"   # Abbastanza difficile
    AS = "AS"   # Difficile
    EAS = "EAS" # Molto difficile


@dataclass(frozen=True)
class Coordinates:
    latitude: float
    longitude: float
    elevation_m: float | None = None

    def __post_init__(self) -> None:
        if not (-90 <= self.latitude <= 90):
            raise ValueError(f"Invalid latitude: {self.latitude}")
        if not (-180 <= self.longitude <= 180):
            raise ValueError(f"Invalid longitude: {self.longitude}")


@dataclass(frozen=True)
class Gradient:
    min_degrees: float
    max_degrees: float
    avg_degrees: float

    def __post_init__(self) -> None:
        if not (0 <= self.min_degrees <= self.max_degrees <= 90):
            raise ValueError("Invalid gradient values")
