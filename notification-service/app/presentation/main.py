from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.application.dtos import CreateNotificationDTO, NotificationOutputDTO
from app.application.use_cases import CreateNotificationUseCase, ListNotificationsUseCase
from app.infrastructure.database import init_db
from app.infrastructure.repository import SqlAlchemyNotificationRepository

app = FastAPI(title="ServiceHub Notification Service")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def startup():
    init_db()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/notifications", response_model=NotificationOutputDTO, status_code=201)
def create_notification(dto: CreateNotificationDTO):
    return CreateNotificationUseCase(SqlAlchemyNotificationRepository()).execute(dto)

@app.get("/notifications", response_model=list[NotificationOutputDTO])
def list_notifications():
    return ListNotificationsUseCase(SqlAlchemyNotificationRepository()).execute()
