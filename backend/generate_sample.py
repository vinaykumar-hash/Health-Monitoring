from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import datetime

def create_lab_report(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "HealthAgent Diagnostics Laboratory")
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 70, "123 Medical Plaza, Suite 400 | City, ST 12345 | Ph: 555-0199")
    
    c.line(50, height - 85, width - 50, height - 85)
    
    # Patient Info
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 110, "Patient Name: John Doe")
    c.setFont("Helvetica", 10)
    c.drawString(50, height - 130, "DOB: 01/15/1980")
    c.drawString(300, height - 110, f"Collection Date: {datetime.date.today().strftime('%Y-%m-%d')}")
    c.drawString(300, height - 130, "Report Date: " + datetime.date.today().strftime('%Y-%m-%d'))
    
    c.line(50, height - 145, width - 50, height - 145)
    
    # Results Header
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, height - 170, "TEST")
    c.drawString(200, height - 170, "RESULT")
    c.drawString(300, height - 170, "FLAG")
    c.drawString(350, height - 170, "UNITS")
    c.drawString(450, height - 170, "REFERENCE RANGE")
    
    c.line(50, height - 180, width - 50, height - 180)
    
    # Test Data (Mix of normal, high, and critical)
    tests = [
        ("Glucose", "125", "H", "mg/dL", "70 - 99"),
        ("BUN", "15", "", "mg/dL", "7 - 20"),
        ("Creatinine", "1.0", "", "mg/dL", "0.6 - 1.2"),
        ("Sodium", "140", "", "mEq/L", "136 - 145"),
        ("Potassium", "6.8", "C", "mEq/L", "3.5 - 5.0"),
        ("Calcium", "9.5", "", "mg/dL", "8.5 - 10.5"),
        ("Total Cholesterol", "245", "H", "mg/dL", "0 - 200"),
        ("HDL Cholesterol", "35", "L", "mg/dL", "40 - 60"),
        ("LDL Cholesterol", "180", "H", "mg/dL", "0 - 100"),
        ("Triglycerides", "150", "", "mg/dL", "0 - 150"),
        ("ALT", "110", "H", "U/L", "7 - 56"),
        ("AST", "85", "H", "U/L", "10 - 40"),
        ("WBC", "12.5", "H", "x10^3/uL", "4.5 - 11.0"),
        ("Hemoglobin", "14.2", "", "g/dL", "13.5 - 17.5"),
        ("Platelets", "250", "", "x10^3/uL", "150 - 400")
    ]
    
    c.setFont("Helvetica", 10)
    y = height - 200
    for name, res, flag, unit, ref in tests:
        c.drawString(50, y, name)
        
        # Highlight abnormal
        if flag:
            c.setFont("Helvetica-Bold", 10)
            if flag == "C":
                c.setFillColorRGB(0.8, 0, 0)
        
        c.drawString(200, y, res)
        c.drawString(300, y, flag)
        
        c.setFont("Helvetica", 10)
        c.setFillColorRGB(0, 0, 0)
        
        c.drawString(350, y, unit)
        c.drawString(450, y, ref)
        
        y -= 20
        
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(50, y - 30, "* Result verified by repeat analysis.")
    c.drawString(50, y - 45, "C = Critical, H = High, L = Low")
    
    c.save()

if __name__ == '__main__':
    create_lab_report('../sample_lab_report.pdf')
    print("Created sample_lab_report.pdf")
