import sys

# 1. Update tools.py
tools_path = "backend/app/agents/tools.py"
with open(tools_path, "r", encoding="utf-8") as f:
    content = f.read()

ecg_regex = '''    # ECG Measurements
    r"(?i)\b(HR|Heart Rate)\b.*?[:\-=]?\s*(\d{2,3}(?:\.\d+)?)\s*(bpm|beats/min)?",
    r"(?i)\b(QRS)\b.*?[:\-=]?\s*(\d{1,3}(?:\.\d+)?)\s*(ms)?",
    r"(?i)\b(PR)\b.*?[:\-=]?\s*(\d{2,3}(?:\.\d+)?)\s*(ms)?",
    r"(?i)\b(QTc?)\b.*?[:\-=]?\s*(\d{2,3}(?:\.\d+)?)\s*(?:/.*?)?(ms)?",'''

if "ECG Measurements" not in content:
    content = content.replace("    # Liver Function", ecg_regex + "\n\n    # Liver Function")
    with open(tools_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated tools.py")

# 2. Update lab_agent.py
lab_path = "backend/app/agents/lab_agent.py"
with open(lab_path, "r", encoding="utf-8") as f:
    content = f.read()

ecg_ref = '''    # ECG Parameters
    "HR": {"min": 60, "max": 100, "unit": "bpm", "critical_low": 40, "critical_high": 130},
    "Heart Rate": {"min": 60, "max": 100, "unit": "bpm", "critical_low": 40, "critical_high": 130},
    "QRS": {"min": 70, "max": 120, "unit": "ms", "critical_low": None, "critical_high": 150},
    "PR": {"min": 120, "max": 200, "unit": "ms", "critical_low": 100, "critical_high": 250},
    "QT": {"min": 300, "max": 440, "unit": "ms", "critical_low": None, "critical_high": 500},
    "QTc": {"min": 350, "max": 460, "unit": "ms", "critical_low": None, "critical_high": 500},'''

if "ECG Parameters" not in content:
    content = content.replace("    # Liver Function", ecg_ref + "\n\n    # Liver Function")
    with open(lab_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated lab_agent.py")

# 3. Update medical_references.py
med_path = "backend/app/agents/medical_references.py"
with open(med_path, "r", encoding="utf-8") as f:
    content = f.read()

ecg_med = '''    # --- ECG Measurements ---
    "HR": {
        "what_it_measures": "Heart Rate - the number of times your heart beats per minute.",
        "why_it_matters": "A normal resting heart rate is critical for healthy blood circulation.",
        "when_high": "Tachycardia. May indicate stress, dehydration, fever, anemia, or an arrhythmia like atrial fibrillation.",
        "when_low": "Bradycardia. Common in athletes, but can indicate heart block, hypothyroidism, or medication side effects.",
        "sources": [
            {"name": "Mayo Clinic - Heart Rate", "url": "https://www.mayoclinic.org/healthy-lifestyle/fitness/expert-answers/heart-rate/faq-20057979", "org": "Mayo Clinic"},
        ],
    },
    "QRS": {
        "what_it_measures": "QRS Duration - the time it takes for the heart's lower chambers (ventricles) to depolarize and contract.",
        "why_it_matters": "A normal QRS ensures the heart is pumping efficiently. A widened QRS indicates an electrical delay.",
        "when_high": "May indicate Bundle Branch Block, ventricular hypertrophy, or hyperkalemia.",
        "when_low": "Not typically clinically significant on its own.",
        "sources": [
            {"name": "MedlinePlus - Electrocardiogram", "url": "https://medlineplus.gov/lab-tests/electrocardiogram/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
    "PR": {
        "what_it_measures": "PR Interval - the time it takes for the electrical signal to travel from the atria to the ventricles.",
        "why_it_matters": "Assesses the communication between the top and bottom chambers of the heart.",
        "when_high": "First-degree AV block. Can be normal in athletes, or caused by medications or heart disease.",
        "when_low": "May indicate an accessory electrical pathway, such as in Wolff-Parkinson-White (WPW) syndrome.",
        "sources": [
            {"name": "MedlinePlus - Electrocardiogram", "url": "https://medlineplus.gov/lab-tests/electrocardiogram/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
    "QTc": {
        "what_it_measures": "Corrected QT Interval - the total time for the ventricles to depolarize and repolarize, adjusted for heart rate.",
        "why_it_matters": "A prolonged QTc increases the risk of dangerous arrhythmias like Torsades de Pointes.",
        "when_high": "Prolonged QT syndrome. Caused by genetics, electrolyte imbalances, or certain medications (like antibiotics or antidepressants).",
        "when_low": "Short QT syndrome. A rare genetic condition that can also cause arrhythmias.",
        "sources": [
            {"name": "Mayo Clinic - Long QT Syndrome", "url": "https://www.mayoclinic.org/diseases-conditions/long-qt-syndrome/symptoms-causes/syc-20352518", "org": "Mayo Clinic"},
        ],
    },'''

if "ECG Measurements" not in content:
    content = content.replace("    # --- Basic Metabolic Panel ---", ecg_med + "\n\n    # --- Basic Metabolic Panel ---")
    with open(med_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Updated medical_references.py")

