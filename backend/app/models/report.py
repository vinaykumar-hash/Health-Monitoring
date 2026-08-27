from sqlalchemy import Column, String, Float, Date, ForeignKey, Enum, DateTime
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import uuid
import datetime
import enum
from app.database import Base

class ReportTypeEnum(str, enum.Enum):
    blood_test = "blood_test"
    ecg = "ecg"
    imaging = "imaging"
    other = "other"

class ReportStatusEnum(str, enum.Enum):
    uploaded = "uploaded"
    processing = "processing"
    extracted = "extracted"
    analyzed = "analyzed"

class MedicalReport(Base):
    __tablename__ = "medical_reports"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"))
    report_type = Column(Enum(ReportTypeEnum))
    report_date = Column(Date)
    file_path = Column(String)
    extracted_data = Column(JSONB)
    status = Column(Enum(ReportStatusEnum), default=ReportStatusEnum.uploaded)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    
    patient = relationship("Patient")
    measurements = relationship("ReportMeasurement", back_populates="report")

class FlagEnum(str, enum.Enum):
    normal = "normal"
    low = "low"
    high = "high"
    critical = "critical"

class ReportMeasurement(Base):
    __tablename__ = "report_measurements"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    report_id = Column(UUID(as_uuid=True), ForeignKey("medical_reports.id"))
    name = Column(String)
    value = Column(Float)
    unit = Column(String)
    reference_range = Column(String)
    flag = Column(Enum(FlagEnum))
    
    report = relationship("MedicalReport", back_populates="measurements")
