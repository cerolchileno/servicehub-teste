from app.application.dtos import CreateServiceRequestDTO
from app.application.use_cases import CreateServiceRequestUseCase, AcceptRequestUseCase

class FakeRepository:
    def __init__(self): self.saved = None
    def save(self, service_request): self.saved = service_request; return service_request
    def list_all(self): return []
    def list_by_customer(self, customer_id): return []
    def list_available(self): return []
    def list_by_provider(self, provider_id): return []
    def accept(self, request_id, provider_id, provider_name):
        self.saved.provider_id = provider_id
        self.saved.provider_name = provider_name
        self.saved.status = "accepted"
        return self.saved
    def update_status(self, request_id, status): return None

def test_customer_creates_service_request_with_high_priority(monkeypatch):
    monkeypatch.delenv("NOTIFICATION_SERVICE_URL", raising=False)
    dto = CreateServiceRequestDTO(customer_id="c1", customer_name="Victor Hugo", phone="21999999999", service_type="Elétrica", description="Tomada queimou", urgency="alta", address="Rua Principal, 100")
    repository = FakeRepository()
    result = CreateServiceRequestUseCase(repository).execute(dto)
    assert result.priority == "high"
    assert result.status == "pending"
    assert repository.saved.id == result.id

def test_provider_accepts_request(monkeypatch):
    monkeypatch.delenv("NOTIFICATION_SERVICE_URL", raising=False)
    repo = FakeRepository()
    created = CreateServiceRequestUseCase(repo).execute(CreateServiceRequestDTO(customer_id="c1", customer_name="Ana", phone="21999999999", service_type="Limpeza", description="Limpeza residencial", urgency="media", address="Centro"))
    accepted = AcceptRequestUseCase(repo).execute(created.id, "p1", "João Prestador")
    assert accepted.status == "accepted"
    assert accepted.provider_name == "João Prestador"
