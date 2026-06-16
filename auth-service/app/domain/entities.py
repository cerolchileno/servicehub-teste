from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4

@dataclass
class User:
    name: str
    email: str
    password_hash: str
    role: str
    specialty: str | None = None
    id: str | None = None
    created_at: datetime | None = None

    def __post_init__(self):
        self.id = self.id or str(uuid4())
        self.created_at = self.created_at or datetime.utcnow()
