from pydantic import BaseModel
from typing import List, Optional, Any
from datetime import date, datetime
import uuid
from app.models.report import ReportTypeEnum, ReportStatusEnum, FlagEnum

class ReportMeasurementBase(BaseModel):
    name: str
    value: float
    unit: str
    reference_range: str
    flag: FlagEnum

class ReportMeasurementCreate(ReportMeasurementBase):
    pass

class ReportMeasurementResponse(ReportMeasurementBase):
    id: uuid.UUID
    report_id: uuid.UUID

    class Config:
        from_attributes = True

class MedicalReportBase(BaseModel):
    report_type: ReportTypeEnum
    report_date: date

class MedicalReportCreate(MedicalReportBase):
    pass

class MedicalReportResponse(MedicalReportBase):
    id: uuid.UUID
    patient_id: uuid.UUID
    file_path: str
    status: ReportStatusEnum
    extracted_data: Optional[Any] = None
    created_at: datetime
    measurements: List[ReportMeasurementResponse] = []

    class Config:
        from_attributes = True
