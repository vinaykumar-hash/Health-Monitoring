import sys

path = "backend/app/services/report_service.py"
with open(path, "r", encoding="utf-8") as f:
    content = f.read()

target = '''        measurement_dicts.append({
            "name": m["name"],
            "value": m["value"],
            "unit": m.get("unit", ""),
            "reference_range": ref_range_str,
            "flag": flag.value,
        })'''

replacement = '''        measurement_dicts.append({
            "name": m["name"],
            "value": m["value"],
            "unit": m.get("unit", ""),
            "reference_range": ref_range_str,
            "flag": flag.value,
            "medical_reference": get_reference_for_measurement(m["name"]),
        })'''

if target in content:
    content = content.replace(target, replacement)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Success")
else:
    print("Target not found in file")
