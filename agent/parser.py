import re

def extract_tables(code):
    return re.findall(r'from\s+([a-zA-Z0-9_.]+)', code, re.IGNORECASE)

def detect_aaowner(code):
    return "aaowner." in code.lower()
