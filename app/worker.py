import os
import shutil
import glob
import time
from sqlalchemy import create_engine, text

# --- Configuration ---
# Update this to your local database connection string
DATABASE_URL = "postgresql://user:password@localhost:5432/cleanup_db"

engine = create_engine(DATABASE_URL)

def get_pending_task():
    """Fetch one pending task from the database."""
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT id, file_path FROM cleanup_tasks WHERE status = 'PENDING' LIMIT 1")
        ).fetchone()
        return result

def update_task_status(task_id, status, error_msg=None):
    """Update task status in the database."""
    with engine.connect() as conn:
        conn.execute(
            text("UPDATE cleanup_tasks SET status = :status, error_log = :err WHERE id = :id"),
            {"status": status, "err": error_msg, "id": task_id}
        )
        conn.commit()

def delete_local_items(path_pattern):
    """
    Finds and deletes files or folders matching a wildcard pattern.
    Example: 'D:/demo/test_*.txt'
    """
    # glob.glob finds all files/folders matching the wildcard
    matched_items = glob.glob(path_pattern)
    
    if not matched_items:
        return False, "No files or folders found matching the pattern."

    try:
        for item in matched_items:
            if os.path.isdir(item):
                shutil.rmtree(item) # Deletes a folder and all contents
                print(f"Successfully deleted folder: {item}")
            else:
                os.remove(item) # Deletes a single file
                print(f"Successfully deleted file: {item}")
        return True, None
    except Exception as e:
        return False, str(e)

def run_worker():
    print("--- Phase 1 Cleanup Worker Started (Local Only) ---")
    print("Monitoring database for new deletion tasks...")
    
    while True:
        task = get_pending_task()
        
        if task:
            task_id, file_path = task
            print(f"Processing Task {task_id}: Target = {file_path}")
            
            # Execute the deletion using glob logic
            success, error = delete_local_items(file_path)

            if success:
                update_task_status(task_id, "SUCCESS")
                print(f"Task {task_id} marked as SUCCESS.")
            else:
                update_task_status(task_id, "FAILED", error)
                print(f"Task {task_id} FAILED: {error}")

        time.sleep(5) # Wait 5 seconds before checking database again

if __name__ == "__main__":
    run_worker()