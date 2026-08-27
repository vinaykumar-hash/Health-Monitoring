from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import text
from app.config import settings

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

try:
    # Truncate tables and cascade
    db.execute(text("TRUNCATE TABLE analysis_results, report_measurements, medical_reports, patients CASCADE;"))
    db.commit()
    print("Database cleared!")
except Exception as e:
    print("Error:", e)
    db.rollback()
finally:
    db.close()
