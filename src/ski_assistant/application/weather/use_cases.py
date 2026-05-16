from dataclasses import dataclass

from ski_assistant.domain.weather.entities import Forecast
from ski_assistant.domain.weather.repository import AbstractForecastRepository


@dataclass
class GetForecastForLocation:
    forecast_repo: AbstractForecastRepository

    async def execute(self, latitude: float, longitude: float, elevation_m: int) -> Forecast:
        forecast = await self.forecast_repo.get_latest(latitude, longitude, elevation_m)
        if forecast is None:
            raise ValueError(f"No forecast available for ({latitude}, {longitude})")
        return forecast
