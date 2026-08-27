from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import datetime

def create_lab_report(filename, date_str, glucose, cholesterol, alt):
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
    c.drawString(300, height - 110, f"Collection Date: {date_str}")
    c.drawString(300, height - 130, f"Report Date: {date_str}")
    c.line(50, height - 145, width - 50, height - 145)
    
    # Results Header
    c.setFont("Helvetica-Bold", 10)
    c.drawString(50, height - 170, "TEST")
    c.drawString(200, height - 170, "RESULT")
    c.drawString(300, height - 170, "FLAG")
    c.drawString(350, height - 170, "UNITS")
    c.drawString(450, height - 170, "REFERENCE RANGE")
    c.line(50, height - 180, width - 50, height - 180)
    
    # Test Data (Dynamic to show trend)
    tests = [
        ("Glucose", str(glucose), "H" if glucose > 99 else "", "mg/dL", "70 - 99"),
        ("Total Cholesterol", str(cholesterol), "H" if cholesterol > 200 else "", "mg/dL", "0 - 200"),
        ("ALT", str(alt), "H" if alt > 56 else "", "U/L", "7 - 56"),
        ("Hemoglobin", "14.5", "", "g/dL", "13.5 - 17.5"),
        ("Platelets", "250", "", "x10^3/uL", "150 - 400")
    ]
    
    c.setFont("Helvetica", 10)
    y = height - 200
    for name, res, flag, unit, ref in tests:
        c.drawString(50, y, name)
        if flag:
            c.setFont("Helvetica-Bold", 10)
        c.drawString(200, y, res)
        c.drawString(300, y, flag)
        c.setFont("Helvetica", 10)
        c.drawString(350, y, unit)
        c.drawString(450, y, ref)
        y -= 20
        
    c.save()

# Generate 5 reports over 5 months showing a worsening trend
base_date = datetime.date(2026, 1, 15)
for i in range(5):
    report_date = base_date + datetime.timedelta(days=30*i)
    # Glucose rises from 95 to 140
    g = 95 + (i * 11)
    # Cholesterol rises from 190 to 240
    c = 190 + (i * 12)
    # ALT rises from 45 to 80
    a = 45 + (i * 8)
    filename = f"../trend_report_month_{i+1}.pdf"
    create_lab_report(filename, report_date.strftime('%Y-%m-%d'), g, c, a)
    print(f"Created {filename}")

