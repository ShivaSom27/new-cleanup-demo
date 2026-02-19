from app.db.session import engine
from app.models import task as models

def reset_database():
    print("Dropping all tables...")
    models.Base.metadata.drop_all(bind=engine)
    print("Creating all tables with updated columns...")
    models.Base.metadata.create_all(bind=engine)
    print("Database has been reset successfully!")

if __name__ == "__main__":
    reset_database()