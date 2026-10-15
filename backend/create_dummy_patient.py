import uuid
import datetime
from app.database import SessionLocal
from app.models.user import User, RoleEnum
from app.models.patient import Patient

db = SessionLocal()
dummy_id = uuid.UUID("00000000-0000-0000-0000-000000000000")

# Check and create User if missing
if not db.query(User).filter(User.id == dummy_id).first():
    user = User(id=dummy_id, email="dummy@test.com", password_hash="dummy", role=RoleEnum.patient)
    db.add(user)
    db.commit()
    print("Dummy user created.")

# Check and create Patient if missing
if not db.query(Patient).filter(Patient.id == dummy_id).first():
    patient = Patient(
        id=dummy_id,
        user_id=dummy_id,
        date_of_birth=datetime.date(1980, 1, 15),
        gender="Male",
        height_cm=175.0,
        weight_kg=80.0,
        medical_history=[]
    )
    db.add(patient)
    db.commit()
    print("Dummy patient created.")
else:
    print("Dummy patient already exists.")
