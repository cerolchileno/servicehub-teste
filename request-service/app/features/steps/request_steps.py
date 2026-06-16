from behave import given, when, then
from app.application.dtos import CreateServiceRequestDTO
from app.application.use_cases import CreateServiceRequestUseCase, AcceptRequestUseCase

class MemoryRepository:
    def save(self, service_request): self.request = service_request; return service_request
    def list_all(self): return [self.request]
    def list_by_customer(self, customer_id): return [self.request]
    def list_available(self): return [self.request] if self.request.status == "pending" else []
    def list_by_provider(self, provider_id): return [self.request] if self.request.provider_id == provider_id else []
    def accept(self, request_id, provider_id, provider_name):
        self.request.provider_id = provider_id
        self.request.provider_name = provider_name
        self.request.status = "accepted"
        return self.request
    def update_status(self, request_id, status): self.request.status = status; return self.request

@given("existe uma solicitação pendente criada por um cliente")
def step_given(context):
    context.repo = MemoryRepository()
    dto = CreateServiceRequestDTO(customer_id="c1", customer_name="Ana Cliente", phone="21988887777", service_type="Limpeza", description="Limpeza pós obra", urgency="alta", address="Rua A, 10")
    context.request = CreateServiceRequestUseCase(context.repo).execute(dto)

@when("o prestador aceita a solicitação")
def step_when(context):
    context.result = AcceptRequestUseCase(context.repo).execute(context.request.id, "p1", "Carlos Técnico")

@then("a solicitação deve ficar com status accepted")
def step_then(context):
    assert context.result.status == "accepted"
    assert context.result.provider_name == "Carlos Técnico"
