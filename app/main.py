from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from pydantic import BaseModel
from typing import Optional, Dict
import uuid

# Import your local database modules
from app.db.session import SessionLocal, get_db
from app.models import task as models

app = FastAPI()  # <--- THIS LINE MUST BE HERE

# --- SCHEMAS (Matches your Images) ---

# Matches Request Image: Payload and Due_at
class TaskCreate(BaseModel):
    task_type: str = "FILE_DELETE"
    file_path: str
    due_at: Optional[datetime] = None
    payload: Optional[Dict] = {"reason": "temp file after OCR"}

# Matches Response Image: Simple ID and Status
class CreateResponse(BaseModel):
    task_id: str
    status: str

# Matches Get Status Image: ID, Status, and Attempts
class StatusResponse(BaseModel):
    task_id: str
    status: str
    attempts: int

# --- ROUTES ---

# 1. CREATE TASK (POST) 
@app.post("/tasks/", response_model=CreateResponse, status_code=201)
def create_task(task_input: TaskCreate, db: Session = Depends(get_db)):
    new_task = models.CleanupTask(
        task_id=str(uuid.uuid4()),
        file_path=task_input.file_path,
        task_type=task_input.task_type,
        due_at=task_input.due_at or datetime.utcnow(),
        payload=task_input.payload,
        status="PENDING",
        attempts=0
    )
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"task_id": new_task.task_id, "status": new_task.status}

# 2. GET STATUS (GET) - Matches Image 1: /cleanup/tasks/<id>
@app.get("/cleanup/tasks/{task_id}", response_model=StatusResponse)
def get_task_status(task_id: str, db: Session = Depends(get_db)):
    task = db.query(models.CleanupTask).filter(models.CleanupTask.task_id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return {
        "task_id": task.task_id,
        "status": task.status,
        "attempts": task.attempts
    }