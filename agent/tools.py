from agent.parser import extract_tables, detect_aaowner

def parse_sas(code):
    return {"tables": extract_tables(code)}

def validate_rules(code):
    issues = []
    if detect_aaowner(code) and "datepart" not in code.lower():
        issues.append("Missing datepart() for aaowner schema")
    return issues

def compare_code(di, eg):
    return f"Compare SAS DI vs SAS EG:
{di}
---
{eg}"

def suggest_fix(code):
    if detect_aaowner(code) and "datepart" not in code.lower():
        return "Apply datepart(column) before joins"
    return "OK"
