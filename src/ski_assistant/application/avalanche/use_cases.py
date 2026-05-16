from dataclasses import dataclass

from ski_assistant.domain.avalanche.entities import Bulletin
from ski_assistant.domain.avalanche.repository import AbstractBulletinRepository


@dataclass
class GetCurrentBulletin:
    bulletin_repo: AbstractBulletinRepository

    async def execute(self, zone_id: str) -> Bulletin:
        bulletin = await self.bulletin_repo.get_latest_for_zone(zone_id)
        if bulletin is None:
            raise ValueError(f"No bulletin available for zone {zone_id!r}")
        return bulletin
