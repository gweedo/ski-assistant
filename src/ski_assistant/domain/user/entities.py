from dataclasses import dataclass, field
from enum import Enum
from uuid import UUID


class Role(str, Enum):
    USER = "user"
    ADMIN = "admin"


@dataclass
class User:
    id: UUID
    email: str
    hashed_password: str
    full_name: str
    roles: list[Role] = field(default_factory=lambda: [Role.USER])
    is_active: bool = True

    def has_role(self, role: Role) -> bool:
        return role in self.roles
