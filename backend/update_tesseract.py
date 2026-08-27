import re

def update_report_service():
    with open('app/services/report_service.py', 'r') as f:
        content = f.read()
    
    # Add tesseract config before the fallback OCR
    new_config = '''
        # If no text extracted (scanned PDF), try OCR
        if not text.strip():
            try:
                import fitz
                import pytesseract
                pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
                from PIL import Image
                import io
                doc = fitz.open(file_path)
                for page in doc:
                    pix = page.get_pixmap(dpi=300)
                    img = Image.open(io.BytesIO(pix.tobytes("png")))
                    text += pytesseract.image_to_string(img)
                doc.close()
            except Exception as e:
                text = f"OCR failed: {str(e)}"
'''
    content = re.sub(
        r'# If no text extracted \(scanned PDF\), try OCR.*?text = f"OCR failed: \{str\(e\)\}"', 
        new_config.strip(), 
        content, 
        flags=re.DOTALL
    )

    # And for image fallback:
    new_config_img = '''
    elif ext in ("png", "jpg", "jpeg"):
        try:
            import pytesseract
            pytesseract.pytesseract.tesseract_cmd = r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
            from PIL import Image
            img = Image.open(file_path)
            text = pytesseract.image_to_string(img)
        except Exception as e:
            text = f"OCR failed: {str(e)}"
'''
    content = re.sub(
        r'elif ext in \("png", "jpg", "jpeg"\):.*?text = f"OCR failed: \{str\(e\)\}"', 
        new_config_img.strip(), 
        content, 
        flags=re.DOTALL
    )

    with open('app/services/report_service.py', 'w') as f:
        f.write(content)

update_report_service()
