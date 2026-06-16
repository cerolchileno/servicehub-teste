from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.application.dtos import RegisterUserDTO, LoginDTO, UserOutputDTO, AuthOutputDTO
from app.application.use_cases import RegisterUserUseCase, LoginUserUseCase
from app.infrastructure.database import init_db
from app.infrastructure.repository import SqlAlchemyUserRepository

app = FastAPI(title="ServiceHub Auth Service")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def startup():
    init_db()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/auth/register", response_model=UserOutputDTO, status_code=201)
def register(dto: RegisterUserDTO):
    try:
        return RegisterUserUseCase(SqlAlchemyUserRepository()).execute(dto)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

@app.post("/auth/login", response_model=AuthOutputDTO)
def login(dto: LoginDTO):
    try:
        return LoginUserUseCase(SqlAlchemyUserRepository()).execute(dto)
    except ValueError as exc:
        raise HTTPException(status_code=401, detail=str(exc))
