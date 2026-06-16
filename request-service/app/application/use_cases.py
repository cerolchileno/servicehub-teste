import os
import requests
from app.domain.entities import ServiceRequest
from app.domain.priority import PriorityStrategyFactory
from app.domain.repositories import ServiceRequestRepository
from app.application.dtos import CreateServiceRequestDTO

class CreateServiceRequestUseCase:
    def __init__(self, repository: ServiceRequestRepository):
        self.repository = repository

    def execute(self, dto: CreateServiceRequestDTO):
        priority = PriorityStrategyFactory.create(dto.urgency).calculate()
        service_request = ServiceRequest(**dto.model_dump(), priority=priority, status="pending")
        saved = self.repository.save(service_request)
        self._notify(saved, f"Novo serviço disponível: {saved.service_type}")
        return saved

    def _notify(self, service_request, message):
        base_url = os.getenv("NOTIFICATION_SERVICE_URL")
        if not base_url:
            return
        try:
            requests.post(f"{base_url}/notifications", json={"request_id": service_request.id, "message": message}, timeout=2)
        except requests.RequestException:
            pass

class ListServiceRequestsUseCase:
    def __init__(self, repository): self.repository = repository
    def execute(self): return self.repository.list_all()

class ListCustomerRequestsUseCase:
    def __init__(self, repository): self.repository = repository
    def execute(self, customer_id: str): return self.repository.list_by_customer(customer_id)

class ListAvailableRequestsUseCase:
    def __init__(self, repository): self.repository = repository
    def execute(self): return self.repository.list_available()

class ListProviderRequestsUseCase:
    def __init__(self, repository): self.repository = repository
    def execute(self, provider_id: str): return self.repository.list_by_provider(provider_id)

class AcceptRequestUseCase:
    def __init__(self, repository): self.repository = repository
    def execute(self, request_id: str, provider_id: str, provider_name: str):
        return self.repository.accept(request_id, provider_id, provider_name)

class UpdateStatusUseCase:
    def __init__(self, repository): self.repository = repository
    def execute(self, request_id: str, status: str): return self.repository.update_status(request_id, status)
