import os
from sqlalchemy import create_engine, Column, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./servicehub.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class ServiceRequestModel(Base):
    __tablename__ = "service_requests"
    id = Column(String, primary_key=True)
    customer_id = Column(String, nullable=False, index=True)
    customer_name = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    service_type = Column(String, nullable=False)
    description = Column(String, nullable=False)
    urgency = Column(String, nullable=False)
    address = Column(String, nullable=False)
    provider_id = Column(String, nullable=True, index=True)
    provider_name = Column(String, nullable=True)
    priority = Column(String, nullable=False)
    status = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False)

def init_db():
    Base.metadata.create_all(bind=engine)
