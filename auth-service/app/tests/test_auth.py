from app.application.dtos import RegisterUserDTO, LoginDTO
from app.application.use_cases import RegisterUserUseCase, LoginUserUseCase

class MemoryUserRepository:
    def __init__(self):
        self.users = {}
    def save(self, user):
        self.users[user.email] = user
        return user
    def find_by_email(self, email):
        return self.users.get(email)
    def find_by_id(self, user_id):
        return next((u for u in self.users.values() if u.id == user_id), None)

def test_register_and_login_customer():
    repo = MemoryUserRepository()
    user = RegisterUserUseCase(repo).execute(RegisterUserDTO(name="Ana Cliente", email="ana@email.com", password="123456", role="customer"))
    result = LoginUserUseCase(repo).execute(LoginDTO(email="ana@email.com", password="123456"))
    assert user.role == "customer"
    assert result["token"]
    assert result["user"].email == "ana@email.com"
