import os
from dotenv import load_dotenv
load_dotenv()

from app.db.session import SessionLocal
from app.models.task import CleanupTask, TaskStatus

def reset():
    db = SessionLocal()
    try:
        # This updates all FAILED tasks back to PENDING
        num_updated = db.query(CleanupTask).filter(
            CleanupTask.status == TaskStatus.FAILED
        ).update({CleanupTask.status: TaskStatus.PENDING})
        
        db.commit()
        print(f"Successfully reset {num_updated} tasks to PENDING!")
        print("Check your Worker terminal (Terminal 2) now.")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    reset()
