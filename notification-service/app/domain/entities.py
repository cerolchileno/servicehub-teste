from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4

@dataclass
class Notification:
    request_id: str
    message: str
    channel: str = "system"
    id: str = None
    created_at: datetime = None

    def __post_init__(self):
        self.id = self.id or str(uuid4())
        self.created_at = self.created_at or datetime.utcnow()
