from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.dependencies import get_db
from app.models.analysis import AnalysisResult, AnalysisStatusEnum
from pydantic import BaseModel
from typing import Optional
import uuid

router = APIRouter(prefix="/reviews", tags=["reviews"])


class ReviewAction(BaseModel):
    doctor_notes: Optional[str] = ""


@router.get("/pending")
def get_pending_reviews(db: Session = Depends(get_db)):
    """Get all analysis results pending doctor review."""
    results = (
        db.query(AnalysisResult)
        .filter(AnalysisResult.status == AnalysisStatusEnum.pending_review)
        .order_by(AnalysisResult.created_at.desc())
        .all()
    )
    return [
        {
            "id": str(r.id),
            "report_id": str(r.report_id),
            "patient_id": str(r.patient_id),
            "risk_assessment": r.risk_assessment,
            "lab_findings": r.lab_findings,
            "ecg_findings": r.ecg_findings,
            "trend_findings": r.trend_findings,
            "recommended_actions": r.recommended_actions,
            "status": r.status.value,
            "created_at": str(r.created_at),
        }
        for r in results
    ]


@router.post("/{review_id}/approve")
def approve_review(review_id: uuid.UUID, action: ReviewAction, db: Session = Depends(get_db)):
    """Doctor approves the AI analysis and recommendations."""
    analysis = db.query(AnalysisResult).filter(AnalysisResult.id == review_id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found.")

    analysis.status = AnalysisStatusEnum.approved
    analysis.doctor_notes = action.doctor_notes or ""
    db.commit()
    return {"status": "approved", "id": str(analysis.id)}


@router.post("/{review_id}/reject")
def reject_review(review_id: uuid.UUID, action: ReviewAction, db: Session = Depends(get_db)):
    """Doctor rejects the AI analysis."""
    analysis = db.query(AnalysisResult).filter(AnalysisResult.id == review_id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found.")

    analysis.status = AnalysisStatusEnum.rejected
    analysis.doctor_notes = action.doctor_notes or ""
    db.commit()
    return {"status": "rejected", "id": str(analysis.id)}


@router.get("/history")
def get_review_history(db: Session = Depends(get_db)):
    """Get all completed reviews (approved + rejected)."""
    results = (
        db.query(AnalysisResult)
        .filter(AnalysisResult.status != AnalysisStatusEnum.pending_review)
        .order_by(AnalysisResult.created_at.desc())
        .all()
    )
    return [
        {
            "id": str(r.id),
            "report_id": str(r.report_id),
            "patient_id": str(r.patient_id),
            "risk_assessment": r.risk_assessment,
            "recommended_actions": r.recommended_actions,
            "status": r.status.value,
            "doctor_notes": r.doctor_notes,
            "created_at": str(r.created_at),
        }
        for r in results
    ]
