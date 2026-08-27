from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import get_db
from app.services.report_service import process_upload
from app.models.report import MedicalReport, ReportTypeEnum
from app.models.analysis import AnalysisResult
from datetime import date
import uuid

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("/upload")
async def upload_report(
    patient_id: uuid.UUID = Form(...),
    report_type: ReportTypeEnum = Form(...),
    report_date: date = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    """Upload a medical report and run the full AI agent analysis pipeline."""
    result = await process_upload(db, patient_id, report_type, report_date, file)
    return result


@router.get("/{report_id}/analysis")
def get_report_analysis(report_id: uuid.UUID, db: Session = Depends(get_db)):
    """Get the AI analysis result for a specific report."""
    analysis = db.query(AnalysisResult).filter(AnalysisResult.report_id == report_id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found for this report.")

    return {
        "analysis_id": str(analysis.id),
        "report_id": str(analysis.report_id),
        "patient_id": str(analysis.patient_id),
        "ecg_findings": analysis.ecg_findings,
        "lab_findings": analysis.lab_findings,
        "trend_findings": analysis.trend_findings,
        "risk_assessment": analysis.risk_assessment,
        "recommended_actions": analysis.recommended_actions,
        "status": analysis.status.value,
        "doctor_notes": analysis.doctor_notes,
        "created_at": str(analysis.created_at),
    }


@router.get("/patient/{patient_id}")
def get_patient_reports(patient_id: uuid.UUID, db: Session = Depends(get_db)):
    """Get all reports for a patient."""
    reports = (
        db.query(MedicalReport)
        .filter(MedicalReport.patient_id == patient_id)
        .order_by(MedicalReport.report_date.desc())
        .all()
    )
    return [
        {
            "id": str(r.id),
            "report_type": r.report_type.value,
            "report_date": str(r.report_date),
            "status": r.status.value,
            "created_at": str(r.created_at),
            "measurements_count": len(r.measurements) if r.measurements else 0,
        }
        for r in reports
    ]
