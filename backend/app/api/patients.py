from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.dependencies import get_db
from app.models.report import MedicalReport, ReportMeasurement
from app.models.analysis import AnalysisResult
from app.agents.medical_references import get_reference_for_measurement
import uuid

router = APIRouter(prefix="/patients", tags=["patients"])


@router.get("/{patient_id}/timeline")
def get_patient_timeline(patient_id: uuid.UUID, db: Session = Depends(get_db)):
    """Get all reports for a patient ordered by date."""
    reports = (
        db.query(MedicalReport)
        .filter(MedicalReport.patient_id == patient_id)
        .order_by(MedicalReport.report_date.desc(), MedicalReport.created_at.desc())
        .all()
    )
    return [
        {
            "id": str(r.id),
            "report_type": r.report_type.value,
            "report_date": str(r.report_date),
            "status": r.status.value,
            "created_at": str(r.created_at),
            "extracted_data": r.extracted_data,
        }
        for r in reports
    ]


@router.get("/{patient_id}/measurements")
def get_patient_measurements(patient_id: uuid.UUID, db: Session = Depends(get_db)):
    """Get all historical measurements for a patient, grouped by measurement name."""
    measurements = (
        db.query(ReportMeasurement)
        .join(MedicalReport)
        .filter(MedicalReport.patient_id == patient_id)
        .order_by(MedicalReport.report_date.asc(), MedicalReport.created_at.asc())
        .all()
    )

    # Group by measurement name
    grouped = {}
    for m in measurements:
        if m.name not in grouped:
            grouped[m.name] = []
        grouped[m.name].append({
            "value": m.value,
            "unit": m.unit,
            "flag": m.flag.value if m.flag else "unknown",
            "report_date": str(m.report.report_date) if m.report else "",
            "reference_range": m.reference_range,
        })

    return grouped


@router.get("/{patient_id}/history")
def get_patient_history(patient_id: uuid.UUID, db: Session = Depends(get_db)):
    """Get full report history with analysis findings for a patient."""
    reports = (
        db.query(MedicalReport)
        .filter(MedicalReport.patient_id == patient_id)
        .order_by(MedicalReport.report_date.desc(), MedicalReport.created_at.desc())
        .all()
    )

    history = []
    for r in reports:
        # Get measurements for this report
        measurements = (
            db.query(ReportMeasurement)
            .filter(ReportMeasurement.report_id == r.id)
            .all()
        )
        measurement_list = [
            {
                "name": m.name,
                "value": m.value,
                "unit": m.unit,
                "reference_range": m.reference_range,
                "flag": m.flag.value if m.flag else "unknown",
                "medical_reference": get_reference_for_measurement(m.name),
            }
            for m in measurements
        ]

        # Get analysis for this report
        analysis = (
            db.query(AnalysisResult)
            .filter(AnalysisResult.report_id == r.id)
            .first()
        )

        analysis_data = None
        if analysis:
            analysis_data = {
                "id": str(analysis.id),
                "lab_findings": analysis.lab_findings,
                "ecg_findings": analysis.ecg_findings,
                "trend_findings": analysis.trend_findings,
                "risk_assessment": analysis.risk_assessment,
                "recommended_actions": analysis.recommended_actions,
                "status": analysis.status.value,
                "doctor_notes": analysis.doctor_notes or "",
            }

        history.append({
            "id": str(r.id),
            "report_type": r.report_type.value,
            "report_date": str(r.report_date),
            "status": r.status.value,
            "created_at": str(r.created_at),
            "measurements_extracted": len(measurement_list),
            "measurements": measurement_list,
            "analysis": analysis_data,
        })

    return history