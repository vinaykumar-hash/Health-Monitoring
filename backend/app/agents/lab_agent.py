import os
import numpy as np
import joblib


# Comprehensive clinical reference ranges
REFERENCE_RANGES = {
    # Metabolic Panel
    "Glucose": {"min": 70, "max": 99, "unit": "mg/dL", "critical_low": 40, "critical_high": 400},
    "BUN": {"min": 7, "max": 20, "unit": "mg/dL", "critical_low": 2, "critical_high": 100},
    "Creatinine": {"min": 0.6, "max": 1.2, "unit": "mg/dL", "critical_low": None, "critical_high": 10},
    "Sodium": {"min": 136, "max": 145, "unit": "mEq/L", "critical_low": 120, "critical_high": 160},
    "Potassium": {"min": 3.5, "max": 5.0, "unit": "mEq/L", "critical_low": 2.5, "critical_high": 6.5},
    "Chloride": {"min": 98, "max": 106, "unit": "mEq/L", "critical_low": 80, "critical_high": 120},
    "CO2": {"min": 23, "max": 29, "unit": "mEq/L", "critical_low": 10, "critical_high": 40},
    "Calcium": {"min": 8.5, "max": 10.5, "unit": "mg/dL", "critical_low": 6.0, "critical_high": 13.0},
    "Phosphorus": {"min": 2.5, "max": 4.5, "unit": "mg/dL", "critical_low": 1.0, "critical_high": 8.0},
    "Magnesium": {"min": 1.7, "max": 2.2, "unit": "mg/dL", "critical_low": 1.0, "critical_high": 4.0},
    "Uric Acid": {"min": 3.0, "max": 7.0, "unit": "mg/dL", "critical_low": None, "critical_high": 12.0},

    # Lipid Panel
    "Total Cholesterol": {"min": 0, "max": 200, "unit": "mg/dL", "critical_low": None, "critical_high": 400},
    "Cholesterol": {"min": 0, "max": 200, "unit": "mg/dL", "critical_low": None, "critical_high": 400},
    "HDL Cholesterol": {"min": 40, "max": 999, "unit": "mg/dL", "critical_low": None, "critical_high": None},
    "HDL": {"min": 40, "max": 999, "unit": "mg/dL", "critical_low": None, "critical_high": None},
    "LDL Cholesterol": {"min": 0, "max": 100, "unit": "mg/dL", "critical_low": None, "critical_high": 300},
    "LDL": {"min": 0, "max": 100, "unit": "mg/dL", "critical_low": None, "critical_high": 300},
    "Triglycerides": {"min": 0, "max": 150, "unit": "mg/dL", "critical_low": None, "critical_high": 500},
    "VLDL": {"min": 5, "max": 40, "unit": "mg/dL", "critical_low": None, "critical_high": None},

    # ECG Parameters
    "HR": {"min": 60, "max": 100, "unit": "bpm", "critical_low": 40, "critical_high": 130},
    "Heart Rate": {"min": 60, "max": 100, "unit": "bpm", "critical_low": 40, "critical_high": 130},
    "QRS": {"min": 70, "max": 120, "unit": "ms", "critical_low": None, "critical_high": 150},
    "PR": {"min": 120, "max": 200, "unit": "ms", "critical_low": 100, "critical_high": 250},
    "QT": {"min": 300, "max": 440, "unit": "ms", "critical_low": None, "critical_high": 500},
    "QTc": {"min": 350, "max": 460, "unit": "ms", "critical_low": None, "critical_high": 500},

    # Liver Function
    "ALT": {"min": 7, "max": 56, "unit": "U/L", "critical_low": None, "critical_high": 1000},
    "AST": {"min": 10, "max": 40, "unit": "U/L", "critical_low": None, "critical_high": 1000},
    "ALP": {"min": 44, "max": 147, "unit": "U/L", "critical_low": None, "critical_high": None},
    "Alkaline Phosphatase": {"min": 44, "max": 147, "unit": "U/L", "critical_low": None, "critical_high": None},
    "Total Bilirubin": {"min": 0.1, "max": 1.2, "unit": "mg/dL", "critical_low": None, "critical_high": 15.0},
    "Bilirubin": {"min": 0.1, "max": 1.2, "unit": "mg/dL", "critical_low": None, "critical_high": 15.0},
    "Direct Bilirubin": {"min": 0.0, "max": 0.3, "unit": "mg/dL", "critical_low": None, "critical_high": None},
    "Albumin": {"min": 3.5, "max": 5.5, "unit": "g/dL", "critical_low": 1.5, "critical_high": None},
    "Total Protein": {"min": 6.0, "max": 8.3, "unit": "g/dL", "critical_low": None, "critical_high": None},
    "GGT": {"min": 0, "max": 65, "unit": "U/L", "critical_low": None, "critical_high": None},

    # Complete Blood Count
    "WBC": {"min": 4.5, "max": 11.0, "unit": "x10^3/uL", "critical_low": 2.0, "critical_high": 30.0},
    "RBC": {"min": 4.5, "max": 5.5, "unit": "x10^6/uL", "critical_low": 2.0, "critical_high": None},
    "Hemoglobin": {"min": 12.0, "max": 17.5, "unit": "g/dL", "critical_low": 7.0, "critical_high": 20.0},
    "Hematocrit": {"min": 36, "max": 50, "unit": "%", "critical_low": 20, "critical_high": 60},
    "Platelets": {"min": 150, "max": 400, "unit": "x10^3/uL", "critical_low": 50, "critical_high": 1000},
    "MCV": {"min": 80, "max": 100, "unit": "fL", "critical_low": None, "critical_high": None},
    "MCH": {"min": 27, "max": 33, "unit": "pg", "critical_low": None, "critical_high": None},
    "MCHC": {"min": 32, "max": 36, "unit": "g/dL", "critical_low": None, "critical_high": None},
    "RDW": {"min": 11.5, "max": 14.5, "unit": "%", "critical_low": None, "critical_high": None},

    # Diabetes Markers
    "HbA1c": {"min": 0, "max": 5.7, "unit": "%", "critical_low": None, "critical_high": 14},
    "Fasting Glucose": {"min": 70, "max": 99, "unit": "mg/dL", "critical_low": 40, "critical_high": 400},

    # Thyroid
    "TSH": {"min": 0.4, "max": 4.0, "unit": "mIU/L", "critical_low": 0.1, "critical_high": 50},
    "T3": {"min": 80, "max": 200, "unit": "ng/dL", "critical_low": None, "critical_high": None},
    "T4": {"min": 5.0, "max": 12.0, "unit": "ug/dL", "critical_low": None, "critical_high": None},
    "Free T4": {"min": 0.8, "max": 1.8, "unit": "ng/dL", "critical_low": None, "critical_high": None},

    # Kidney
    "eGFR": {"min": 90, "max": 999, "unit": "mL/min", "critical_low": 15, "critical_high": None},
    "Microalbumin": {"min": 0, "max": 30, "unit": "mg/L", "critical_low": None, "critical_high": None},

    # Iron Studies
    "Iron": {"min": 60, "max": 170, "unit": "ug/dL", "critical_low": None, "critical_high": None},
    "Ferritin": {"min": 12, "max": 300, "unit": "ng/mL", "critical_low": None, "critical_high": 1000},
    "TIBC": {"min": 250, "max": 370, "unit": "ug/dL", "critical_low": None, "critical_high": None},

    # Vitamins
    "Vitamin D": {"min": 30, "max": 100, "unit": "ng/mL", "critical_low": 10, "critical_high": None},
    "Vitamin B12": {"min": 200, "max": 900, "unit": "pg/mL", "critical_low": 100, "critical_high": None},
    "Folate": {"min": 2.7, "max": 17.0, "unit": "ng/mL", "critical_low": None, "critical_high": None},

    # Cardiac Markers
    "Troponin I": {"min": 0, "max": 0.04, "unit": "ng/mL", "critical_low": None, "critical_high": 0.4},
    "CRP": {"min": 0, "max": 3.0, "unit": "mg/L", "critical_low": None, "critical_high": None},
    "ESR": {"min": 0, "max": 20, "unit": "mm/hr", "critical_low": None, "critical_high": None},

    # Coagulation
    "PT": {"min": 11, "max": 13.5, "unit": "seconds", "critical_low": None, "critical_high": 30},
    "INR": {"min": 0.8, "max": 1.1, "unit": "", "critical_low": None, "critical_high": 5.0},
    "aPTT": {"min": 25, "max": 35, "unit": "seconds", "critical_low": None, "critical_high": 100},

    # Urinalysis
    "pH (Urine)": {"min": 4.5, "max": 8.0, "unit": "", "critical_low": None, "critical_high": None},
    "Specific Gravity": {"min": 1.005, "max": 1.030, "unit": "", "critical_low": None, "critical_high": None},
}


class LabAgent:
    """Real Lab Agent: rule-based reference range checking + ML risk prediction."""

    def __init__(self):
        self.reference_ranges = REFERENCE_RANGES
        self.risk_model = None
        weights_path = os.path.join(os.path.dirname(__file__), "../ml/lab_risk/weights/xgboost.pkl")

        if os.path.exists(weights_path):
            try:
                self.risk_model = joblib.load(weights_path)
                self.model_loaded = True
            except Exception:
                self.model_loaded = False
        else:
            self.model_loaded = False

    def analyze(self, measurements: list[dict]) -> dict:
        """
        Analyze a list of lab measurements.

        Args:
            measurements: list of dicts with keys 'name', 'value', 'unit'.

        Returns:
            dict with flags, summary, critical_count, and ml_risk_score.
        """
        flags = []
        critical_count = 0
        abnormal_count = 0

        for m in measurements:
            name = m.get("name", "")
            value = m.get("value")
            if value is None:
                continue

            try:
                value = float(value)
            except (ValueError, TypeError):
                continue

            flag_result = self._check_single(name, value)
            flags.append(flag_result)

            if flag_result["flag"] == "critical":
                critical_count += 1
            elif flag_result["flag"] in ("high", "low"):
                abnormal_count += 1

        # ML risk prediction
        ml_risk_score = self._predict_risk(measurements)

        return {
            "flags": flags,
            "total_measurements": len(measurements),
            "abnormal_count": abnormal_count,
            "critical_count": critical_count,
            "ml_risk_score": round(ml_risk_score, 4),
            "summary": self._generate_summary(flags, critical_count, abnormal_count),
        }

    def _check_single(self, name: str, value: float) -> dict:
        """Check a single measurement against reference ranges."""
        ref = self._find_reference(name)

        if ref is None:
            return {
                "measurement": name,
                "value": value,
                "flag": "unknown",
                "reference_range": "N/A",
                "message": f"No reference range available for {name}.",
            }

        ref_str = f"{ref['min']}-{ref['max']} {ref['unit']}"

        # Check critical first
        if ref.get("critical_low") is not None and value <= ref["critical_low"]:
            return {
                "measurement": name,
                "value": value,
                "flag": "critical",
                "reference_range": ref_str,
                "message": f"CRITICAL LOW: {name} = {value} {ref['unit']} (critical threshold: {ref['critical_low']})",
            }
        if ref.get("critical_high") is not None and value >= ref["critical_high"]:
            return {
                "measurement": name,
                "value": value,
                "flag": "critical",
                "reference_range": ref_str,
                "message": f"CRITICAL HIGH: {name} = {value} {ref['unit']} (critical threshold: {ref['critical_high']})",
            }

        # Check normal range
        if value < ref["min"]:
            return {
                "measurement": name,
                "value": value,
                "flag": "low",
                "reference_range": ref_str,
                "message": f"LOW: {name} = {value} {ref['unit']} (normal: {ref_str})",
            }
        if value > ref["max"]:
            return {
                "measurement": name,
                "value": value,
                "flag": "high",
                "reference_range": ref_str,
                "message": f"HIGH: {name} = {value} {ref['unit']} (normal: {ref_str})",
            }

        return {
            "measurement": name,
            "value": value,
            "flag": "normal",
            "reference_range": ref_str,
            "message": f"NORMAL: {name} = {value} {ref['unit']}",
        }

    def _find_reference(self, name: str) -> dict | None:
        """Find the reference range for a measurement, case-insensitive fuzzy match."""
        # Direct match
        if name in self.reference_ranges:
            return self.reference_ranges[name]

        # Case-insensitive match
        name_lower = name.lower().strip()
        for key, ref in self.reference_ranges.items():
            if key.lower() == name_lower:
                return ref

        # Partial match
        for key, ref in self.reference_ranges.items():
            if key.lower() in name_lower or name_lower in key.lower():
                return ref

        return None

    def _predict_risk(self, measurements: list[dict]) -> float:
        """Run the XGBoost model if loaded, else return heuristic risk."""
        if not self.model_loaded or not measurements:
            # Heuristic fallback
            return self._heuristic_risk(measurements)

        try:
            # Build a simple feature vector from available measurements
            feature_names = ["Glucose", "Cholesterol", "Hemoglobin", "WBC", "Platelets",
                             "Creatinine", "ALT", "AST", "Sodium", "Potassium"]
            features = []
            for fn in feature_names:
                val = None
                for m in measurements:
                    if m.get("name", "").lower() == fn.lower():
                        val = float(m["value"])
                        break
                features.append(val if val is not None else 0.0)

            features_array = np.array([features])
            prob = self.risk_model.predict_proba(features_array)[0][1]
            return float(prob)
        except Exception:
            return self._heuristic_risk(measurements)

    def _heuristic_risk(self, measurements: list[dict]) -> float:
        """Calculate risk from flags when ML model is unavailable."""
        if not measurements:
            return 0.0
        flags = [self._check_single(m.get("name", ""), float(m.get("value", 0))) for m in measurements if m.get("value")]
        critical = sum(1 for f in flags if f["flag"] == "critical")
        abnormal = sum(1 for f in flags if f["flag"] in ("high", "low"))
        total = len(flags) or 1
        return min(1.0, (critical * 0.3 + abnormal * 0.1) / max(total * 0.1, 1))

    def _generate_summary(self, flags: list, critical_count: int, abnormal_count: int) -> str:
        """Generate a human-readable summary."""
        if critical_count > 0:
            return f"URGENT: {critical_count} critical value(s) detected. Immediate medical attention required."
        elif abnormal_count > 3:
            return f"Multiple abnormalities detected ({abnormal_count} out-of-range values). Clinical review recommended."
        elif abnormal_count > 0:
            return f"{abnormal_count} value(s) outside normal range. Monitor and retest if needed."
        else:
            return "All values within normal reference ranges."


# Singleton
lab_agent = LabAgent()
