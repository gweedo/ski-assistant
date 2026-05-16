from abc import ABC, abstractmethod

from ski_assistant.domain.weather.entities import Forecast


class AbstractForecastRepository(ABC):
    @abstractmethod
    async def get_latest(self, latitude: float, longitude: float, elevation_m: int) -> Forecast | None: ...

    @abstractmethod
    async def save(self, forecast: Forecast) -> Forecast: ...
