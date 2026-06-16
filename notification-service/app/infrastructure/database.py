import os
from sqlalchemy import create_engine, Column, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./notifications.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class NotificationModel(Base):
    __tablename__ = "notifications"
    id = Column(String, primary_key=True)
    request_id = Column(String, nullable=False)
    message = Column(String, nullable=False)
    channel = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False)

def init_db():
    Base.metadata.create_all(bind=engine)
