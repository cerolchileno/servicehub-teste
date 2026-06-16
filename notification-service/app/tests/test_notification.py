from app.application.dtos import CreateNotificationDTO
from app.application.use_cases import CreateNotificationUseCase

class FakeRepository:
    def save(self, notification): return notification
    def list_all(self): return []

def test_create_notification():
    dto = CreateNotificationDTO(request_id="123", message="Pedido criado")
    result = CreateNotificationUseCase(FakeRepository()).execute(dto)
    assert result.request_id == "123"
    assert result.channel == "system"
