import re

KNOWN_MEASUREMENTS = {
    "glucose", "fasting glucose", "random glucose", "blood glucose",
    "bun", "blood urea nitrogen", "creatinine", "sodium", "potassium",
    "chloride", "co2", "bicarbonate", "calcium", "phosphorus", "magnesium", "uric acid",
    "total cholesterol", "cholesterol", "hdl", "hdl cholesterol", "ldl", "ldl cholesterol",
    "triglycerides", "vldl",
    "alt", "sgpt", "ast", "sgot", "alp", "alkaline phosphatase",
    "total bilirubin", "bilirubin", "direct bilirubin", "albumin", "total protein", "ggt",
    "wbc", "white blood cell", "rbc", "red blood cell",
    "hemoglobin", "haemoglobin", "hb", "hgb",
    "hematocrit", "hct", "platelets", "platelet count",
    "mcv", "mch", "mchc", "rdw",
    "hba1c", "glycated hemoglobin",
    "tsh", "t3", "t4", "free t4", "free t3",
    "egfr", "gfr",
    "iron", "serum iron", "ferritin", "tibc",
    "vitamin d", "vitamin b12", "folate", "folic acid",
    "troponin", "troponin i", "troponin t", "crp", "c-reactive protein", "esr",
    "pt", "prothrombin time", "inr", "aptt",
    "ph", "specific gravity", "microalbumin",
    "d-dimer", "d dimer", "fibrinogen",
    "blood pressure", "systolic", "diastolic",
    "heart rate", "pulse", "temperature", "oxygen saturation", "spo2",
    "bmi", "weight", "height",
    "hr", "heart rate", "qrs", "qrs duration", "pr", "pr interval", "qt", "qt interval", "qtc", "qtc interval",
}

def extract_measurements_from_text(text: str) -> list[dict]:
    measurements = []
    seen = set()
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', ' ', text)
    
    # Strategy 1: Flattened tabular data (PyMuPDF format)
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    i = 0
    while i < len(lines) - 1:
        current_line = lines[i]
        next_line = lines[i+1]
        name_lower = current_line.lower().strip().rstrip(":")
        
        # Exception for phone numbers parsed as "Ph"
        if name_lower == "ph" and "555" in next_line:
            i += 1
            continue
            
        if name_lower in KNOWN_MEASUREMENTS:
            value_str = next_line.strip()
            match = re.search(r'^(\d+\.?\d*)', value_str)
            if match:
                try:
                    value = float(match.group(1))
                    unit = ""
                    for offset in range(1, 4):
                        if i + offset + 1 < len(lines):
                            potential_unit = lines[i + offset + 1].strip()
                            if re.match(r'^[a-zA-Z%\/\^\*x]+$', potential_unit) and potential_unit not in ("H", "L", "C", "N"):
                                unit = potential_unit
                                break
                    
                    key = name_lower + "_" + str(value)
                    if key not in seen:
                        seen.add(key)
                        measurements.append({
                            "name": _normalize_name(current_line),
                            "value": value,
                            "unit": unit,
                        })
                except ValueError:
                    pass
        i += 1
        
    # Strategy 2: Single-line data (Tesseract OCR format)
    pattern = r"(?P<name>[A-Za-z][A-Za-z\s\-\(\)\.\/]+?)\s*[:=]?\s*(?P<value>\d+\.?\d*)\s*(?P<unit>[A-Za-z%\/\^\*x]+(?:[\s\/][A-Za-z0-9\^]+)*)?"
    for line in lines:
        for match in re.finditer(pattern, line):
            name = match.group("name").strip().rstrip(":= ").lower()
            
            # Exception for phone numbers
            if name == "ph" and "555" in match.group("value"):
                continue
                
            is_known = name in KNOWN_MEASUREMENTS
            if not is_known:
                continue
                
            try:
                value = float(match.group("value"))
            except ValueError:
                continue
                
            key = name + "_" + str(value)
            if key not in seen:
                seen.add(key)
                unit = match.group("unit").strip() if match.group("unit") else ""
                measurements.append({
                    "name": _normalize_name(name),
                    "value": value,
                    "unit": unit,
                })
                
    return measurements

def _normalize_name(name: str) -> str:
    mapping = {
        "fasting glucose": "Glucose", "random glucose": "Glucose", "blood glucose": "Glucose",
        "sgpt": "ALT", "sgot": "AST", "hb": "Hemoglobin", "hgb": "Hemoglobin", "haemoglobin": "Hemoglobin",
        "hct": "Hematocrit", "platelet count": "Platelets", "white blood cell": "WBC", "red blood cell": "RBC",
        "total cholesterol": "Total Cholesterol", "hdl cholesterol": "HDL Cholesterol", "ldl cholesterol": "LDL Cholesterol",
        "alkaline phosphatase": "ALP", "total bilirubin": "Total Bilirubin", "direct bilirubin": "Direct Bilirubin",
        "total protein": "Total Protein", "free t4": "Free T4", "free t3": "Free T3", "troponin i": "Troponin I",
        "troponin t": "Troponin T", "vitamin d": "Vitamin D", "vitamin b12": "Vitamin B12", "folic acid": "Folate",
        "c-reactive protein": "CRP", "prothrombin time": "PT", "blood urea nitrogen": "BUN",
        "glycated hemoglobin": "HbA1c", "specific gravity": "Specific Gravity", "d-dimer": "D-Dimer",
        "d dimer": "D-Dimer", "oxygen saturation": "SpO2", "heart rate": "Heart Rate", "blood pressure": "Blood Pressure",
    }
    name_lower = name.lower().strip()
    if name_lower in mapping:
        return mapping[name_lower]
    return name.strip().title()
