from behave import given, when, then
from app.application.dtos import CreateNotificationDTO
from app.application.use_cases import CreateNotificationUseCase

class MemoryRepository:
    def save(self, notification): return notification
    def list_all(self): return []

@given("uma mensagem de notificação")
def step_given(context):
    context.dto = CreateNotificationDTO(request_id="abc", message="Nova solicitação")

@when("a notificação for registrada")
def step_when(context):
    context.result = CreateNotificationUseCase(MemoryRepository()).execute(context.dto)

@then("o canal deve ser system")
def step_then(context):
    assert context.result.channel == "system"
