import shutil
import uuid
import os
from fastapi import UploadFile
from sqlalchemy.orm import Session
from app.models.report import MedicalReport, ReportTypeEnum, ReportStatusEnum, ReportMeasurement, FlagEnum
from app.models.analysis import AnalysisResult, AnalysisStatusEnum
from app.agents.tools import extract_measurements_from_text
from app.agents.lab_agent import lab_agent, REFERENCE_RANGES
from app.agents.trend_agent import trend_agent
from app.agents.medical_references import get_reference_for_measurement
from app.agents.risk_agent import risk_agent
from app.agents.ecg_vision_agent import ecg_vision_agent
from datetime import date

UPLOAD_DIR = "uploads/"


def _get_pytesseract():
    """Import pytesseract and configure the Windows binary path if needed."""
    import pytesseract
    if shutil.which("tesseract") is None:
        win_path = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        if os.path.exists(win_path):
            pytesseract.pytesseract.tesseract_cmd = win_path
    return pytesseract


def _run_ocr(file_path: str) -> str:
    """Extract text from a PDF or image file."""
    ext = file_path.rsplit(".", 1)[-1].lower()
    text = ""

    if ext == "pdf":
        try:
            import fitz  # PyMuPDF
            doc = fitz.open(file_path)
            for page in doc:
                text += page.get_text()
            doc.close()
        except Exception:
            text = ""

        # If no text extracted (scanned PDF), try OCR
        if len(text.strip()) < 150:
            try:
                import fitz
                from PIL import Image
                import io
                pytesseract = _get_pytesseract()
                doc = fitz.open(file_path)
                for page in doc:
                    pix = page.get_pixmap(dpi=300)
                    img = Image.open(io.BytesIO(pix.tobytes("png")))
                    text += pytesseract.image_to_string(img)
                doc.close()
            except Exception as e:
                text = f"OCR failed: {str(e)}"

    elif ext in ("png", "jpg", "jpeg"):
        try:
            from PIL import Image
            pytesseract = _get_pytesseract()
            img = Image.open(file_path)
            text = pytesseract.image_to_string(img)
        except Exception as e:
            text = f"OCR failed: {str(e)}"

    return text


def _determine_flag(name: str, value: float) -> FlagEnum:
    """Determine the flag for a measurement value."""
    ref = None
    name_lower = name.lower().strip()
    for key, r in REFERENCE_RANGES.items():
        if key.lower() == name_lower or name_lower in key.lower() or key.lower() in name_lower:
            ref = r
            break

    if ref is None:
        return FlagEnum.normal

    if ref.get("critical_low") is not None and value <= ref["critical_low"]:
        return FlagEnum.critical
    if ref.get("critical_high") is not None and value >= ref["critical_high"]:
        return FlagEnum.critical
    if value < ref["min"]:
        return FlagEnum.low
    if value > ref["max"]:
        return FlagEnum.high
    return FlagEnum.normal


async def process_upload(
    db: Session,
    patient_id: uuid.UUID,
    report_type: ReportTypeEnum,
    report_date: date,
    file: UploadFile,
) -> dict:
    """
    Full pipeline: save file -> OCR -> extract measurements -> run agents -> save analysis.
    """
    # 1. Save file
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_extension = file.filename.split(".")[-1]
    file_path = f"{UPLOAD_DIR}{uuid.uuid4()}.{file_extension}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # 2. Create report record
    report = MedicalReport(
        patient_id=patient_id,
        report_type=report_type,
        report_date=report_date,
        file_path=file_path,
        status=ReportStatusEnum.processing,
    )
    db.add(report)
    db.commit()
    db.refresh(report)

    # 3. Run OCR
    ocr_text = _run_ocr(file_path)

    # 4. Extract measurements from OCR text
    extracted = extract_measurements_from_text(ocr_text)

    # 5. Save measurements to DB
    measurement_dicts = []
    for m in extracted:
        ref = None
        for key, r in REFERENCE_RANGES.items():
            if key.lower() == m["name"].lower():
                ref = r
                break

        ref_range_str = f"{ref['min']}-{ref['max']} {ref['unit']}" if ref else "N/A"
        flag = _determine_flag(m["name"], m["value"])

        db_measurement = ReportMeasurement(
            report_id=report.id,
            name=m["name"],
            value=m["value"],
            unit=m.get("unit", ""),
            reference_range=ref_range_str,
            flag=flag,
        )
        db.add(db_measurement)
        measurement_dicts.append({
            "name": m["name"],
            "value": m["value"],
            "unit": m.get("unit", ""),
            "reference_range": ref_range_str,
            "flag": flag.value,
            "medical_reference": get_reference_for_measurement(m["name"]),
        })

    report.extracted_data = {"ocr_text_length": len(ocr_text), "measurements": measurement_dicts}
    report.status = ReportStatusEnum.extracted
    db.commit()

    # 6. Run Lab Agent
    lab_findings = lab_agent.analyze(measurement_dicts)

    # 7. Run Trend Agent
    trend_findings = trend_agent.analyze(
        db, patient_id, measurement_dicts, current_report_id=report.id
    )

    # 8. Run ECG Agent
    ecg_findings = {"predicted_class": "N/A", "confidence": 0.0, "abnormalities": [], "note": "Not an ECG report."}
    if report_type == ReportTypeEnum.ecg:
        if file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
            # Vision AI for ECG Images
            ecg_findings = ecg_vision_agent.analyze(file_path)
        else:
            # 1D Signal AI for Digital ECGs (.dat / .csv)
            try:
                from app.agents.ecg_agent import ecg_agent
                import wfdb
                signal, _ = wfdb.rdsamp(file_path.rsplit(".", 1)[0])
                ecg_findings = ecg_agent.analyze(signal.T)
            except Exception as e:
                ecg_findings = {"predicted_class": "N/A", "confidence": 0.0, "abnormalities": [], "note": f"ECG signal analysis skipped: {str(e)}"}
    else:
        # 8.5 Auto-detect ECG images if uploaded as blood_test by accident
        is_ecg_image = any(m["name"] in ["HR", "Heart Rate", "QRS", "PR", "QT", "QTc"] for m in measurement_dicts)
        if is_ecg_image and file_path.lower().endswith(('.png', '.jpg', '.jpeg')):
            ecg_findings = ecg_vision_agent.analyze(file_path)

    # 9. Run Risk Agent
    risk_assessment = risk_agent.assess(lab_findings, ecg_findings, trend_findings)

    # 10. Generate recommended actions
    recommended_actions = risk_assessment.get("recommendations", [])

    # 11. Save AnalysisResult
    analysis = AnalysisResult(
        report_id=report.id,
        patient_id=patient_id,
        ecg_findings=ecg_findings,
        lab_findings=lab_findings,
        trend_findings=trend_findings,
        risk_assessment=risk_assessment,
        recommended_actions=recommended_actions,
        status=AnalysisStatusEnum.pending_review if risk_assessment.get("needs_review") else AnalysisStatusEnum.approved,
    )
    db.add(analysis)

    report.status = ReportStatusEnum.analyzed
    db.commit()
    db.refresh(analysis)

    return {
        "report_id": str(report.id),
        "status": report.status.value,
        "measurements_extracted": len(measurement_dicts),
        "measurements": measurement_dicts,
        "lab_findings": lab_findings,
        "ecg_findings": ecg_findings,
        "trend_findings": trend_findings,
        "risk_assessment": risk_assessment,
        "recommended_actions": recommended_actions,
        "analysis_id": str(analysis.id),
        "review_status": analysis.status.value,
    }