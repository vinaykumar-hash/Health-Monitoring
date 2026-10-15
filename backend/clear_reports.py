from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import text
from app.config import settings

engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
db = SessionLocal()

try:
    db.execute(text("TRUNCATE TABLE analysis_results, report_measurements, medical_reports CASCADE;"))
    db.commit()
    print("All uploaded records have been cleared from the database!")
except Exception as e:
    print("Error:", e)
    db.rollback()
finally:
    db.close()
