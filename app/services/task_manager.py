from sqlalchemy.orm import Session
from app.models.task import CleanupTask, TaskStatus, FailedTasksArchive, CleanupTaskLog

def handle_task_failure(db: Session, task: CleanupTask, error_msg: str):
    task.attempts += 1
    
    # Log the attempt (cleanup_task_logs table)
    log = CleanupTaskLog(task_id=task.task_id, message=error_msg, attempt_number=task.attempts)
    db.add(log)

    if task.attempts >= task.max_retries:
        task.status = TaskStatus.EXPIRED
        # Archive the task (failed_tasks_archive table)
        archive = FailedTasksArchive(
            task_id=task.task_id, 
            file_path=task.file_path, 
            payload=task.payload
        )
        db.add(archive)
    else:
        task.status = TaskStatus.PENDING  # Set back to retry
    
    db.commit()