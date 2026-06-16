from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.application.dtos import CreateServiceRequestDTO, ServiceRequestOutputDTO, AcceptRequestDTO, StatusDTO
from app.application.use_cases import CreateServiceRequestUseCase, ListServiceRequestsUseCase, ListCustomerRequestsUseCase, ListAvailableRequestsUseCase, ListProviderRequestsUseCase, AcceptRequestUseCase, UpdateStatusUseCase
from app.infrastructure.database import init_db
from app.infrastructure.repository import SqlAlchemyServiceRequestRepository

app = FastAPI(title="ServiceHub Request Service")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.on_event("startup")
def startup(): init_db()

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/requests", response_model=ServiceRequestOutputDTO, status_code=201)
def create_request(dto: CreateServiceRequestDTO):
    return CreateServiceRequestUseCase(SqlAlchemyServiceRequestRepository()).execute(dto)

@app.get("/requests", response_model=list[ServiceRequestOutputDTO])
def list_requests():
    return ListServiceRequestsUseCase(SqlAlchemyServiceRequestRepository()).execute()

@app.get("/requests/customer/{customer_id}", response_model=list[ServiceRequestOutputDTO])
def list_customer_requests(customer_id: str):
    return ListCustomerRequestsUseCase(SqlAlchemyServiceRequestRepository()).execute(customer_id)

@app.get("/requests/available", response_model=list[ServiceRequestOutputDTO])
def list_available_requests():
    return ListAvailableRequestsUseCase(SqlAlchemyServiceRequestRepository()).execute()

@app.get("/requests/provider/{provider_id}", response_model=list[ServiceRequestOutputDTO])
def list_provider_requests(provider_id: str):
    return ListProviderRequestsUseCase(SqlAlchemyServiceRequestRepository()).execute(provider_id)

@app.patch("/requests/{request_id}/accept", response_model=ServiceRequestOutputDTO)
def accept_request(request_id: str, dto: AcceptRequestDTO):
    updated = AcceptRequestUseCase(SqlAlchemyServiceRequestRepository()).execute(request_id, dto.provider_id, dto.provider_name)
    if not updated: raise HTTPException(status_code=400, detail="Serviço indisponível ou já aceito")
    return updated

@app.patch("/requests/{request_id}/status", response_model=ServiceRequestOutputDTO)
def update_status(request_id: str, dto: StatusDTO):
    allowed = ["pending", "accepted", "in_progress", "finished", "cancelled"]
    if dto.status not in allowed: raise HTTPException(status_code=400, detail="Status inválido")
    updated = UpdateStatusUseCase(SqlAlchemyServiceRequestRepository()).execute(request_id, dto.status)
    if not updated: raise HTTPException(status_code=404, detail="Solicitação não encontrada")
    return updated
