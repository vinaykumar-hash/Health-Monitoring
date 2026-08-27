import uuid
from app.database import SessionLocal
from app.models.user import User, RoleEnum
from app.models.patient import Patient

db = SessionLocal()
dummy_id = uuid.UUID("00000000-0000-0000-0000-000000000000")

# Check if exists
if not db.query(User).filter(User.id == dummy_id).first():
    user = User(id=dummy_id, email="dummy@test.com", password_hash="dummy", role=RoleEnum.patient)
    db.add(user)
    db.commit()
    
    patient = Patient(id=dummy_id, user_id=dummy_id, gender="M")
    db.add(patient)
    db.commit()
    print("Dummy patient created.")
else:
    print("Dummy patient already exists.")
