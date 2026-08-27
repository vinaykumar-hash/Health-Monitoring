from sqlalchemy import Column, String, DateTime, Enum, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
import uuid
import datetime
import enum
from app.database import Base


class AnalysisStatusEnum(str, enum.Enum):
    pending_review = "pending_review"
    approved = "approved"
    rejected = "rejected"


class AnalysisResult(Base):
    __tablename__ = "analysis_results"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    report_id = Column(UUID(as_uuid=True), ForeignKey("medical_reports.id"), nullable=False)
    patient_id = Column(UUID(as_uuid=True), ForeignKey("patients.id"), nullable=False)
    ecg_findings = Column(JSONB, default={})
    lab_findings = Column(JSONB, default={})
    trend_findings = Column(JSONB, default={})
    risk_assessment = Column(JSONB, default={})
    recommended_actions = Column(JSONB, default=[])
    status = Column(Enum(AnalysisStatusEnum), default=AnalysisStatusEnum.pending_review)
    doctor_notes = Column(String, default="")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    report = relationship("MedicalReport")
    patient = relationship("Patient")
