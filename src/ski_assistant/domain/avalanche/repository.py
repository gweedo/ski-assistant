from abc import ABC, abstractmethod
from datetime import date
from uuid import UUID

from ski_assistant.domain.avalanche.entities import Bulletin


class AbstractBulletinRepository(ABC):
    @abstractmethod
    async def get_latest_for_zone(self, zone_id: str) -> Bulletin | None: ...

    @abstractmethod
    async def get_for_date(self, zone_id: str, on_date: date) -> Bulletin | None: ...

    @abstractmethod
    async def save(self, bulletin: Bulletin) -> Bulletin: ...
