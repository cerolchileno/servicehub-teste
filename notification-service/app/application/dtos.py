from pydantic import BaseModel, Field
from datetime import datetime

class CreateNotificationDTO(BaseModel):
    request_id: str
    message: str = Field(min_length=3)
    channel: str = "system"

class NotificationOutputDTO(BaseModel):
    id: str
    request_id: str
    message: str
    channel: str
    created_at: datetime
