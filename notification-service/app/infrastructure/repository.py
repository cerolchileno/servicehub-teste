from app.domain.entities import Notification
from app.domain.repositories import NotificationRepository
from app.infrastructure.database import SessionLocal, NotificationModel

class SqlAlchemyNotificationRepository(NotificationRepository):
    def save(self, notification: Notification):
        with SessionLocal() as session:
            session.merge(NotificationModel(**notification.__dict__))
            session.commit()
            return notification

    def list_all(self):
        with SessionLocal() as session:
            rows = session.query(NotificationModel).order_by(NotificationModel.created_at.desc()).all()
            return [Notification(id=row.id, request_id=row.request_id, message=row.message, channel=row.channel, created_at=row.created_at) for row in rows]
