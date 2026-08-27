"""
Medical Reference Sources for Patient Education.

Maps each lab test to trusted, official medical sources so patients
can read authoritative explanations of what each test measures,
why it matters, and what normal/abnormal values mean.

Primary sources:
  - MedlinePlus (U.S. National Library of Medicine / NIH)
  - Mayo Clinic Laboratories
  - ABIM Laboratory Reference Ranges
"""

MEDICAL_REFERENCES = {
    # --- ECG Measurements ---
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
    },

    # --- Basic Metabolic Panel ---
    "Glucose": {
        "what_it_measures": "Blood sugar level. Glucose is the body's main source of energy.",
        "why_it_matters": "High glucose may indicate diabetes or prediabetes. Low glucose (hypoglycemia) can cause dizziness, confusion, or fainting.",
        "when_high": "May suggest diabetes, prediabetes, Cushing syndrome, or stress response. Fasting glucose above 126 mg/dL on two separate tests typically indicates diabetes.",
        "when_low": "May indicate hypoglycemia, excess insulin, liver disease, or adrenal insufficiency.",
        "sources": [
            {"name": "MedlinePlus - Blood Glucose Test", "url": "https://medlineplus.gov/bloodsugar.html", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Glucose Test", "url": "https://www.mayoclinic.org/tests-procedures/blood-sugar-test/about/pac-20393295", "org": "Mayo Clinic"},
            {"name": "ABIM Reference Ranges", "url": "https://www.abim.org/Media/bfijryql/laboratory-reference-ranges.pdf", "org": "American Board of Internal Medicine"},
        ],
    },
    "BUN": {
        "what_it_measures": "Blood Urea Nitrogen - a waste product filtered by the kidneys.",
        "why_it_matters": "Evaluates kidney function. BUN rises when kidneys cannot filter waste effectively.",
        "when_high": "May suggest kidney disease, dehydration, high-protein diet, heart failure, or urinary tract obstruction.",
        "when_low": "May indicate liver disease, malnutrition, or overhydration.",
        "sources": [
            {"name": "MedlinePlus - BUN Test", "url": "https://medlineplus.gov/lab-tests/bun-blood-urea-nitrogen/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - BUN Test", "url": "https://www.mayoclinic.org/tests-procedures/blood-urea-nitrogen/about/pac-20384821", "org": "Mayo Clinic"},
        ],
    },
    "Creatinine": {
        "what_it_measures": "A waste product from normal muscle metabolism, filtered by kidneys.",
        "why_it_matters": "One of the most important markers of kidney function. Elevated creatinine usually means reduced kidney filtration.",
        "when_high": "May indicate kidney disease, kidney infection, reduced blood flow to kidneys, or muscle breakdown.",
        "when_low": "May suggest low muscle mass or advanced liver disease. Usually not clinically significant.",
        "sources": [
            {"name": "MedlinePlus - Creatinine Test", "url": "https://medlineplus.gov/lab-tests/creatinine-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Creatinine Test", "url": "https://www.mayoclinic.org/tests-procedures/creatinine-test/about/pac-20384646", "org": "Mayo Clinic"},
        ],
    },
    "Sodium": {
        "what_it_measures": "An essential electrolyte that regulates fluid balance and nerve/muscle function.",
        "why_it_matters": "Sodium imbalances can affect blood pressure, hydration, and nerve signaling.",
        "when_high": "May indicate dehydration, Cushing syndrome, or excess salt intake (hypernatremia).",
        "when_low": "May suggest overhydration, kidney disease, heart failure, or SIADH (hyponatremia).",
        "sources": [
            {"name": "MedlinePlus - Sodium Blood Test", "url": "https://medlineplus.gov/lab-tests/sodium-blood-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Sodium Test", "url": "https://www.mayoclinic.org/tests-procedures/sodium-blood-test/about/pac-20393736", "org": "Mayo Clinic"},
        ],
    },
    "Potassium": {
        "what_it_measures": "An essential electrolyte critical for heart rhythm, muscle contraction, and nerve function.",
        "why_it_matters": "Both high and low potassium can cause dangerous heart rhythm abnormalities.",
        "when_high": "May indicate kidney failure, Addison's disease, or medication side effects. Critically high potassium is a medical emergency (risk of cardiac arrest).",
        "when_low": "May suggest diuretic use, vomiting/diarrhea, or aldosterone excess. Can cause muscle weakness and arrhythmias.",
        "sources": [
            {"name": "MedlinePlus - Potassium Test", "url": "https://medlineplus.gov/lab-tests/potassium-blood-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Potassium Test", "url": "https://www.mayoclinic.org/tests-procedures/potassium-blood-test/about/pac-20393731", "org": "Mayo Clinic"},
        ],
    },
    "Calcium": {
        "what_it_measures": "A mineral essential for bones, teeth, muscle contraction, and nerve signaling.",
        "why_it_matters": "Abnormal calcium levels can indicate bone disorders, parathyroid issues, or kidney disease.",
        "when_high": "May suggest hyperparathyroidism, cancer, excessive vitamin D, or kidney disease.",
        "when_low": "May indicate vitamin D deficiency, hypoparathyroidism, kidney failure, or malnutrition.",
        "sources": [
            {"name": "MedlinePlus - Calcium Blood Test", "url": "https://medlineplus.gov/lab-tests/calcium-blood-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Calcium Test", "url": "https://www.mayoclinic.org/tests-procedures/calcium-blood-test/about/pac-20393544", "org": "Mayo Clinic"},
        ],
    },

    # --- Lipid Panel ---
    "Total Cholesterol": {
        "what_it_measures": "Total amount of cholesterol in the blood, including HDL, LDL, and VLDL.",
        "why_it_matters": "High cholesterol is a major risk factor for heart disease and stroke.",
        "when_high": "Increases risk of atherosclerosis (plaque buildup in arteries), heart attack, and stroke.",
        "when_low": "Rarely a concern, but extremely low levels may be associated with malnutrition or liver disease.",
        "sources": [
            {"name": "MedlinePlus - Cholesterol Levels", "url": "https://medlineplus.gov/cholesterollevelswhatyouneedtoknow.html", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Cholesterol Test", "url": "https://www.mayoclinic.org/tests-procedures/cholesterol-test/about/pac-20384601", "org": "Mayo Clinic"},
        ],
    },
    "HDL Cholesterol": {
        "what_it_measures": "High-Density Lipoprotein - the 'good' cholesterol that removes other forms of cholesterol from the bloodstream.",
        "why_it_matters": "Higher HDL levels are protective against heart disease.",
        "when_high": "Generally beneficial. Very high levels (>100 mg/dL) are uncommon and may warrant investigation.",
        "when_low": "Increases cardiovascular risk. Low HDL is associated with metabolic syndrome and type 2 diabetes.",
        "sources": [
            {"name": "MedlinePlus - HDL: The Good Cholesterol", "url": "https://medlineplus.gov/hdlthegoodcholesterol.html", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - HDL Cholesterol", "url": "https://www.mayoclinic.org/diseases-conditions/high-blood-cholesterol/in-depth/hdl-cholesterol/art-20046388", "org": "Mayo Clinic"},
        ],
    },
    "LDL Cholesterol": {
        "what_it_measures": "Low-Density Lipoprotein - the 'bad' cholesterol that builds up in artery walls.",
        "why_it_matters": "High LDL is one of the strongest predictors of cardiovascular disease.",
        "when_high": "Directly contributes to plaque formation in arteries, increasing risk of heart attack and stroke.",
        "when_low": "Generally desirable. Very low levels are usually not a concern.",
        "sources": [
            {"name": "MedlinePlus - LDL: The Bad Cholesterol", "url": "https://medlineplus.gov/ldlthebadcholesterol.html", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - High Cholesterol", "url": "https://www.mayoclinic.org/diseases-conditions/high-blood-cholesterol/symptoms-causes/syc-20350800", "org": "Mayo Clinic"},
        ],
    },
    "Triglycerides": {
        "what_it_measures": "A type of fat (lipid) in the blood. Calories not used immediately are converted to triglycerides.",
        "why_it_matters": "High triglycerides contribute to arterial hardening and increase the risk of heart disease.",
        "when_high": "Associated with obesity, uncontrolled diabetes, hypothyroidism, kidney disease, and excess alcohol.",
        "when_low": "May indicate malnutrition, malabsorption, or hyperthyroidism. Rarely a concern.",
        "sources": [
            {"name": "MedlinePlus - Triglycerides", "url": "https://medlineplus.gov/triglycerides.html", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Triglycerides", "url": "https://www.mayoclinic.org/diseases-conditions/high-blood-cholesterol/in-depth/triglycerides/art-20048186", "org": "Mayo Clinic"},
        ],
    },

    # --- Liver Function ---
    "ALT": {
        "what_it_measures": "Alanine Aminotransferase (SGPT) - an enzyme found primarily in liver cells.",
        "why_it_matters": "ALT is one of the most important markers for liver health. It leaks into the blood when liver cells are damaged.",
        "when_high": "May indicate hepatitis, fatty liver disease, cirrhosis, medication toxicity (e.g., acetaminophen), or alcohol-related liver damage.",
        "when_low": "Normal finding. Low ALT is not clinically significant.",
        "sources": [
            {"name": "MedlinePlus - ALT Blood Test", "url": "https://medlineplus.gov/lab-tests/alt-blood-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Liver Function Tests", "url": "https://www.mayoclinic.org/tests-procedures/liver-function-tests/about/pac-20394595", "org": "Mayo Clinic"},
        ],
    },
    "AST": {
        "what_it_measures": "Aspartate Aminotransferase (SGOT) - an enzyme found in the liver, heart, and muscles.",
        "why_it_matters": "Elevated AST, especially alongside high ALT, strongly suggests liver damage.",
        "when_high": "May indicate liver disease, heart attack, muscle injury, or medication toxicity.",
        "when_low": "Normal finding. Low AST is not clinically significant.",
        "sources": [
            {"name": "MedlinePlus - AST Test", "url": "https://medlineplus.gov/lab-tests/ast-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Liver Function Tests", "url": "https://www.mayoclinic.org/tests-procedures/liver-function-tests/about/pac-20394595", "org": "Mayo Clinic"},
        ],
    },
    "Total Bilirubin": {
        "what_it_measures": "A yellow pigment produced when red blood cells break down, processed by the liver.",
        "why_it_matters": "Elevated bilirubin causes jaundice (yellowing of skin/eyes) and may indicate liver or gallbladder problems.",
        "when_high": "May suggest liver disease, bile duct obstruction, hemolytic anemia, or Gilbert syndrome.",
        "when_low": "Normal finding. Not clinically significant.",
        "sources": [
            {"name": "MedlinePlus - Bilirubin Test", "url": "https://medlineplus.gov/lab-tests/bilirubin-blood-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Bilirubin Test", "url": "https://www.mayoclinic.org/tests-procedures/bilirubin/about/pac-20393041", "org": "Mayo Clinic"},
        ],
    },
    "Albumin": {
        "what_it_measures": "A protein made by the liver that keeps fluid in the bloodstream.",
        "why_it_matters": "Low albumin may indicate liver disease, kidney disease, or malnutrition.",
        "when_high": "Usually indicates dehydration rather than a disease process.",
        "when_low": "May suggest liver disease, nephrotic syndrome, malnutrition, or chronic inflammation.",
        "sources": [
            {"name": "MedlinePlus - Albumin Blood Test", "url": "https://medlineplus.gov/lab-tests/albumin-blood-test/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },

    # --- Hematology / CBC ---
    "Hemoglobin": {
        "what_it_measures": "The protein in red blood cells that carries oxygen throughout the body.",
        "why_it_matters": "Low hemoglobin (anemia) causes fatigue, weakness, and shortness of breath. High hemoglobin may indicate polycythemia.",
        "when_high": "May suggest polycythemia vera, dehydration, chronic lung disease, or living at high altitude.",
        "when_low": "Indicates anemia. Common causes include iron deficiency, vitamin B12 deficiency, chronic disease, or blood loss.",
        "sources": [
            {"name": "MedlinePlus - Hemoglobin Test", "url": "https://medlineplus.gov/lab-tests/hemoglobin-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Complete Blood Count", "url": "https://www.mayoclinic.org/tests-procedures/complete-blood-count/about/pac-20384919", "org": "Mayo Clinic"},
        ],
    },
    "WBC": {
        "what_it_measures": "White Blood Cell count - the cells that fight infection.",
        "why_it_matters": "High WBC often indicates infection or inflammation. Low WBC may suggest immune deficiency.",
        "when_high": "May indicate bacterial infection, inflammation, leukemia, stress response, or corticosteroid use.",
        "when_low": "May suggest bone marrow disorders, autoimmune diseases, severe infections, or chemotherapy effects.",
        "sources": [
            {"name": "MedlinePlus - WBC Count", "url": "https://medlineplus.gov/lab-tests/white-blood-count/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Complete Blood Count", "url": "https://www.mayoclinic.org/tests-procedures/complete-blood-count/about/pac-20384919", "org": "Mayo Clinic"},
        ],
    },
    "RBC": {
        "what_it_measures": "Red Blood Cell count - the cells that carry oxygen.",
        "why_it_matters": "Abnormal RBC counts affect oxygen delivery to tissues.",
        "when_high": "May indicate polycythemia, dehydration, or chronic hypoxia.",
        "when_low": "Indicates anemia. May be caused by blood loss, nutritional deficiency, or bone marrow problems.",
        "sources": [
            {"name": "MedlinePlus - RBC Count", "url": "https://medlineplus.gov/lab-tests/red-blood-cell-count/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
    "Platelets": {
        "what_it_measures": "Cell fragments that help blood clot.",
        "why_it_matters": "Low platelets increase bleeding risk. High platelets may increase clotting risk.",
        "when_high": "May indicate infection, inflammation, iron deficiency, or myeloproliferative disorders.",
        "when_low": "May suggest bone marrow disorders, autoimmune conditions (ITP), viral infections, or medication effects.",
        "sources": [
            {"name": "MedlinePlus - Platelet Count", "url": "https://medlineplus.gov/lab-tests/platelet-count/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Complete Blood Count", "url": "https://www.mayoclinic.org/tests-procedures/complete-blood-count/about/pac-20384919", "org": "Mayo Clinic"},
        ],
    },
    "Hematocrit": {
        "what_it_measures": "The percentage of blood volume made up of red blood cells.",
        "why_it_matters": "Reflects the oxygen-carrying capacity of blood. Closely related to hemoglobin.",
        "when_high": "May indicate dehydration, polycythemia, or chronic lung disease.",
        "when_low": "Indicates anemia, blood loss, or nutritional deficiency.",
        "sources": [
            {"name": "MedlinePlus - Hematocrit Test", "url": "https://medlineplus.gov/lab-tests/hematocrit-test/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
    "MCV": {
        "what_it_measures": "Mean Corpuscular Volume - the average size of red blood cells.",
        "why_it_matters": "Helps classify the type of anemia (microcytic, normocytic, or macrocytic).",
        "when_high": "Macrocytic anemia - may indicate vitamin B12 or folate deficiency, liver disease, or hypothyroidism.",
        "when_low": "Microcytic anemia - typically caused by iron deficiency or thalassemia.",
        "sources": [
            {"name": "MedlinePlus - MCV Test", "url": "https://medlineplus.gov/lab-tests/mcv-mean-corpuscular-volume/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
    "MCH": {
        "what_it_measures": "Mean Corpuscular Hemoglobin - the average amount of hemoglobin per red blood cell.",
        "why_it_matters": "Works alongside MCV to classify types of anemia.",
        "when_high": "May indicate macrocytic anemia (B12 or folate deficiency).",
        "when_low": "May indicate iron deficiency anemia.",
        "sources": [
            {"name": "MedlinePlus - MCH Test", "url": "https://medlineplus.gov/lab-tests/mch-mean-corpuscular-hemoglobin/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
    "MCHC": {
        "what_it_measures": "Mean Corpuscular Hemoglobin Concentration - the average concentration of hemoglobin in red blood cells.",
        "why_it_matters": "Helps determine if red blood cells are carrying the right amount of hemoglobin.",
        "when_high": "May indicate hereditary spherocytosis or severe dehydration.",
        "when_low": "May indicate iron deficiency anemia or thalassemia.",
        "sources": [
            {"name": "MedlinePlus - MCHC Test", "url": "https://medlineplus.gov/lab-tests/mchc-mean-corpuscular-hemoglobin-concentration/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },

    # --- Thyroid ---
    "TSH": {
        "what_it_measures": "Thyroid-Stimulating Hormone - controls the thyroid gland's hormone production.",
        "why_it_matters": "The most sensitive screening test for thyroid disorders.",
        "when_high": "Suggests hypothyroidism (underactive thyroid). Symptoms: fatigue, weight gain, cold sensitivity.",
        "when_low": "Suggests hyperthyroidism (overactive thyroid). Symptoms: weight loss, rapid heartbeat, anxiety.",
        "sources": [
            {"name": "MedlinePlus - TSH Test", "url": "https://medlineplus.gov/lab-tests/tsh-thyroid-stimulating-hormone-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Thyroid Tests", "url": "https://www.mayoclinic.org/diseases-conditions/hypothyroidism/diagnosis-treatment/drc-20350289", "org": "Mayo Clinic"},
        ],
    },

    # --- Diabetes Monitoring ---
    "HbA1c": {
        "what_it_measures": "Glycated Hemoglobin - reflects average blood sugar over the past 2-3 months.",
        "why_it_matters": "The gold standard for diabetes monitoring. Does not require fasting.",
        "when_high": "Above 6.5% indicates diabetes. 5.7-6.4% indicates prediabetes.",
        "when_low": "Below 5.7% is normal. Very low values may indicate frequent hypoglycemia.",
        "sources": [
            {"name": "MedlinePlus - HbA1c Test", "url": "https://medlineplus.gov/lab-tests/hemoglobin-a1c-hba1c-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - A1C Test", "url": "https://www.mayoclinic.org/tests-procedures/a1c-test/about/pac-20384643", "org": "Mayo Clinic"},
        ],
    },

    # --- Iron Studies ---
    "Iron": {
        "what_it_measures": "The amount of iron circulating in the blood.",
        "why_it_matters": "Iron is essential for making hemoglobin. Deficiency is the most common nutritional disorder worldwide.",
        "when_high": "May indicate hemochromatosis, liver disease, or iron poisoning.",
        "when_low": "Iron deficiency anemia - the most common cause of anemia globally.",
        "sources": [
            {"name": "MedlinePlus - Iron Tests", "url": "https://medlineplus.gov/lab-tests/iron-tests/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
    "Ferritin": {
        "what_it_measures": "A protein that stores iron inside cells. Blood ferritin reflects total body iron stores.",
        "why_it_matters": "The best single test to evaluate iron deficiency.",
        "when_high": "May indicate iron overload (hemochromatosis), inflammation, liver disease, or infection.",
        "when_low": "Strongly suggests iron deficiency, even before anemia develops.",
        "sources": [
            {"name": "MedlinePlus - Ferritin Test", "url": "https://medlineplus.gov/lab-tests/ferritin-blood-test/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },

    # --- Vitamins ---
    "Vitamin D": {
        "what_it_measures": "A hormone-like vitamin essential for calcium absorption and bone health.",
        "why_it_matters": "Vitamin D deficiency is extremely common and linked to bone weakness, immune dysfunction, and mood disorders.",
        "when_high": "Rarely from sun exposure. Usually caused by excessive supplementation. Can cause calcium buildup.",
        "when_low": "May cause osteoporosis, muscle weakness, increased infection risk, and fatigue.",
        "sources": [
            {"name": "MedlinePlus - Vitamin D Test", "url": "https://medlineplus.gov/lab-tests/vitamin-d-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Vitamin D", "url": "https://www.mayoclinic.org/drugs-supplements-vitamin-d/art-20363792", "org": "Mayo Clinic"},
        ],
    },
    "Vitamin B12": {
        "what_it_measures": "A vitamin essential for nerve function, DNA synthesis, and red blood cell production.",
        "why_it_matters": "Deficiency can cause irreversible nerve damage if untreated.",
        "when_high": "May indicate liver disease or myeloproliferative disorders. Usually not dangerous.",
        "when_low": "May cause megaloblastic anemia, numbness/tingling, memory problems, and fatigue.",
        "sources": [
            {"name": "MedlinePlus - Vitamin B12", "url": "https://medlineplus.gov/lab-tests/vitamin-b-test/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },

    # --- Cardiac ---
    "Troponin I": {
        "what_it_measures": "A protein released when heart muscle cells are damaged.",
        "why_it_matters": "The primary test used to diagnose heart attacks. Elevated troponin = heart muscle injury.",
        "when_high": "CRITICAL: Strongly suggests acute myocardial infarction (heart attack), myocarditis, or other heart injury.",
        "when_low": "Normal finding. Indicates no detectable heart muscle damage.",
        "sources": [
            {"name": "MedlinePlus - Troponin Test", "url": "https://medlineplus.gov/lab-tests/troponin-test/", "org": "U.S. National Library of Medicine (NIH)"},
            {"name": "Mayo Clinic - Troponin", "url": "https://www.mayoclinic.org/diseases-conditions/heart-attack/diagnosis-treatment/drc-20373112", "org": "Mayo Clinic"},
        ],
    },
    "CRP": {
        "what_it_measures": "C-Reactive Protein - produced by the liver in response to inflammation.",
        "why_it_matters": "A general marker of inflammation in the body. Used to assess infection and cardiovascular risk.",
        "when_high": "May indicate infection, autoimmune disease, or cardiovascular risk.",
        "when_low": "Normal finding.",
        "sources": [
            {"name": "MedlinePlus - CRP Test", "url": "https://medlineplus.gov/lab-tests/c-reactive-protein-crp-test/", "org": "U.S. National Library of Medicine (NIH)"},
        ],
    },
}


# Fallback reference for tests not in the dictionary
DEFAULT_REFERENCE = {
    "what_it_measures": "This test measures a specific biomarker in your blood or body fluids.",
    "why_it_matters": "Your doctor ordered this test to evaluate a specific aspect of your health.",
    "when_high": "Values above the reference range may require follow-up with your healthcare provider.",
    "when_low": "Values below the reference range may require follow-up with your healthcare provider.",
    "sources": [
        {"name": "MedlinePlus - Medical Tests", "url": "https://medlineplus.gov/lab-tests/", "org": "U.S. National Library of Medicine (NIH)"},
        {"name": "ABIM Reference Ranges", "url": "https://www.abim.org/Media/bfijryql/laboratory-reference-ranges.pdf", "org": "American Board of Internal Medicine"},
    ],
}


def get_reference_for_measurement(name: str) -> dict:
    """Look up the medical reference for a given measurement name."""
    # Direct match
    if name in MEDICAL_REFERENCES:
        return MEDICAL_REFERENCES[name]

    # Case-insensitive match
    name_lower = name.lower().strip()
    for key, ref in MEDICAL_REFERENCES.items():
        if key.lower() == name_lower:
            return ref

    # Partial match
    for key, ref in MEDICAL_REFERENCES.items():
        if key.lower() in name_lower or name_lower in key.lower():
            return ref

    return DEFAULT_REFERENCE