import re

text = "QT/QTc : 318 / 375 ms"
pattern = r"(?i)\b(QTc?)\b.*?[:\-=]?\s*(\d{2,3}(?:\.\d+)?)\s*(?:/.*?)?(ms)?"
matches = re.findall(pattern, text)
print(matches)

pattern2 = r"(?i)\b(QTc?)\b(?:/QTc?)?.*?[:\-=]?\s*(?:\d{2,3}(?:\.\d+)?\s*/\s*)?(\d{2,3}(?:\.\d+)?)\s*(ms)?"
matches2 = re.findall(pattern2, text)
print("Pattern 2 QTc value:", matches2)
