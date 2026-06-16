from app.domain.entities import ServiceRequest
from app.domain.repositories import ServiceRequestRepository
from app.infrastructure.database import SessionLocal, ServiceRequestModel

class SqlAlchemyServiceRequestRepository(ServiceRequestRepository):
    def _to_entity(self, row):
        if not row: return None
        return ServiceRequest(id=row.id, customer_id=row.customer_id, customer_name=row.customer_name, phone=row.phone, service_type=row.service_type, description=row.description, urgency=row.urgency, address=row.address, provider_id=row.provider_id, provider_name=row.provider_name, priority=row.priority, status=row.status, created_at=row.created_at)

    def save(self, service_request: ServiceRequest):
        with SessionLocal() as session:
            session.merge(ServiceRequestModel(**service_request.__dict__))
            session.commit()
            return service_request

    def list_all(self):
        with SessionLocal() as session:
            rows = session.query(ServiceRequestModel).order_by(ServiceRequestModel.created_at.desc()).all()
            return [self._to_entity(row) for row in rows]

    def list_by_customer(self, customer_id: str):
        with SessionLocal() as session:
            rows = session.query(ServiceRequestModel).filter(ServiceRequestModel.customer_id == customer_id).order_by(ServiceRequestModel.created_at.desc()).all()
            return [self._to_entity(row) for row in rows]

    def list_available(self):
        with SessionLocal() as session:
            rows = session.query(ServiceRequestModel).filter(ServiceRequestModel.status == "pending").order_by(ServiceRequestModel.created_at.desc()).all()
            return [self._to_entity(row) for row in rows]

    def list_by_provider(self, provider_id: str):
        with SessionLocal() as session:
            rows = session.query(ServiceRequestModel).filter(ServiceRequestModel.provider_id == provider_id).order_by(ServiceRequestModel.created_at.desc()).all()
            return [self._to_entity(row) for row in rows]

    def accept(self, request_id: str, provider_id: str, provider_name: str):
        with SessionLocal() as session:
            row = session.get(ServiceRequestModel, request_id)
            if not row or row.status != "pending": return None
            row.provider_id = provider_id
            row.provider_name = provider_name
            row.status = "accepted"
            session.commit()
            session.refresh(row)
            return self._to_entity(row)

    def update_status(self, request_id: str, status: str):
        with SessionLocal() as session:
            row = session.get(ServiceRequestModel, request_id)
            if not row: return None
            row.status = status
            session.commit()
            session.refresh(row)
            return self._to_entity(row)
