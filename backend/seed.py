import uuid
import datetime
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.patient import Patient
from app.models.user import User

def seed_db():
    db = SessionLocal()
    
    # Check for user
    dummy_user_id = uuid.UUID("00000000-0000-0000-0000-000000000000")
    user = db.query(User).filter_by(id=dummy_user_id).first()
    if not user:
        user = User(
            id=dummy_user_id,
            email="dummy@healthagent.com",
            hashed_password="fake",
            first_name="John",
            last_name="Doe",
            role="patient"
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
    patient = db.query(Patient).filter_by(user_id=dummy_user_id).first()
    if not patient:
        patient = Patient(
            id=dummy_user_id,
            user_id=dummy_user_id,
            date_of_birth=datetime.date(1980, 1, 15),
            gender="Male",
            height_cm=175.0,
            weight_kg=80.0,
            medical_history=[]
        )
        db.add(patient)
        db.commit()
    print("Seed complete!")

if __name__ == '__main__':
    seed_db()
