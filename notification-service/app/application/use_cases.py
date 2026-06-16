from app.domain.entities import Notification
from app.domain.repositories import NotificationRepository
from app.application.dtos import CreateNotificationDTO

class CreateNotificationUseCase:
    def __init__(self, repository: NotificationRepository):
        self.repository = repository

    def execute(self, dto: CreateNotificationDTO):
        notification = Notification(**dto.model_dump())
        return self.repository.save(notification)

class ListNotificationsUseCase:
    def __init__(self, repository: NotificationRepository):
        self.repository = repository

    def execute(self):
        return self.repository.list_all()
