from app.domain.entities import User
from app.domain.repositories import UserRepository
from app.infrastructure.database import SessionLocal, UserModel

class SqlAlchemyUserRepository(UserRepository):
    def _to_entity(self, row):
        if not row:
            return None
        return User(id=row.id, name=row.name, email=row.email, password_hash=row.password_hash, role=row.role, specialty=row.specialty, created_at=row.created_at)

    def save(self, user: User):
        with SessionLocal() as session:
            model = UserModel(**user.__dict__)
            session.merge(model)
            session.commit()
            return user

    def find_by_email(self, email: str):
        with SessionLocal() as session:
            return self._to_entity(session.query(UserModel).filter(UserModel.email == email).first())

    def find_by_id(self, user_id: str):
        with SessionLocal() as session:
            return self._to_entity(session.get(UserModel, user_id))
