from pydantic import BaseModel, Field
from datetime import datetime

class CreateServiceRequestDTO(BaseModel):
    customer_id: str = Field(min_length=1)
    customer_name: str = Field(min_length=3)
    phone: str = Field(min_length=8)
    service_type: str = Field(min_length=3)
    description: str = Field(min_length=5)
    urgency: str
    address: str = Field(min_length=5)

class AcceptRequestDTO(BaseModel):
    provider_id: str = Field(min_length=1)
    provider_name: str = Field(min_length=3)

class StatusDTO(BaseModel):
    status: str

class ServiceRequestOutputDTO(BaseModel):
    id: str
    customer_id: str
    customer_name: str
    phone: str
    service_type: str
    description: str
    urgency: str
    address: str
    provider_id: str | None = None
    provider_name: str | None = None
    priority: str
    status: str
    created_at: datetime
