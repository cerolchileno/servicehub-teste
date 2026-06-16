from app.application.dtos import RegisterUserDTO, LoginDTO
from app.application.security import hash_password, verify_password, create_token
from app.domain.entities import User

class RegisterUserUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, dto: RegisterUserDTO):
        role = dto.role.lower().strip()
        if role not in ["customer", "provider"]:
            raise ValueError("Tipo de usuário inválido")
        if role == "provider" and not dto.specialty:
            raise ValueError("Prestador deve informar especialidade")
        if self.repository.find_by_email(dto.email):
            raise ValueError("E-mail já cadastrado")
        user = User(name=dto.name, email=dto.email, password_hash=hash_password(dto.password), role=role, specialty=dto.specialty)
        return self.repository.save(user)

class LoginUserUseCase:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, dto: LoginDTO):
        user = self.repository.find_by_email(dto.email)
        if not user or not verify_password(dto.password, user.password_hash):
            raise ValueError("Credenciais inválidas")
        return {"token": create_token(user.id, user.role), "user": user}
