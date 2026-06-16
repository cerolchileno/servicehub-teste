from behave import given, when, then
from app.application.dtos import RegisterUserDTO, LoginDTO
from app.application.use_cases import RegisterUserUseCase, LoginUserUseCase

class MemoryUserRepository:
    def __init__(self): self.users = {}
    def save(self, user): self.users[user.email] = user; return user
    def find_by_email(self, email): return self.users.get(email)
    def find_by_id(self, user_id): return None

@given("um cliente novo na plataforma")
def step_given(context):
    context.repo = MemoryUserRepository()
    context.dto = RegisterUserDTO(name="Ana Cliente", email="ana@email.com", password="123456", role="customer")

@when("o cliente realiza cadastro e login")
def step_when(context):
    RegisterUserUseCase(context.repo).execute(context.dto)
    context.result = LoginUserUseCase(context.repo).execute(LoginDTO(email="ana@email.com", password="123456"))

@then("o sistema deve retornar um token de acesso")
def step_then(context):
    assert context.result["token"]
