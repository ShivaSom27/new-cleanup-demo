from sqlalchemy import Column, String, DateTime, JSON, Integer
from datetime import datetime
from app.db.session import Base
import uuid

class CleanupTask(Base):
    __tablename__ = "cleanup_tasks"

    task_id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    task_type = Column(String, default="FILE_DELETE")
    file_path = Column(String, nullable=False)
    status = Column(String, default="PENDING")
    due_at = Column(DateTime, default=datetime.utcnow)
    payload = Column(JSON, nullable=True)
    attempts = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)