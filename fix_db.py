from app.db.session import SessionLocal
from app.models import task as models

def inject_rules():
    db = SessionLocal()
    try:
        # Check if Rule 1 exists
        exists = db.query(models.CleanupTaskType).filter_by(id=1).first()
        if not exists:
            rule = models.CleanupTaskType(
                id=1,
                name="Immediate Delete",
                description="Deletes files immediately",
                retention_days=0
            )
            db.add(rule)
            db.commit()
            print("SUCCESS: Rule #1 (Immediate Delete) has been added to the database!")
        else:
            print("Rule #1 already exists in the database.")
    except Exception as e:
        print(f"ERROR: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    inject_rules()