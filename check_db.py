from app.db.session import SessionLocal
from app.models.task import CleanupTask

db = SessionLocal()
tasks = db.query(CleanupTask).all()
print(f"Total tasks in DB: {len(tasks)}")
for t in tasks:
    print(f"ID: {t.task_id} | Status: {t.status} | Path: {t.file_path}")
db.close()imp