from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4

@dataclass
class ServiceRequest:
    customer_id: str
    customer_name: str
    phone: str
    service_type: str
    description: str
    urgency: str
    address: str
    id: str | None = None
    provider_id: str | None = None
    provider_name: str | None = None
    priority: str = "normal"
    status: str = "pending"
    created_at: datetime | None = None

    def __post_init__(self):
        self.id = self.id or str(uuid4())
        self.created_at = self.created_at or datetime.utcnow()
