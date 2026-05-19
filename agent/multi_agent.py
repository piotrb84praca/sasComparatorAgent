from vertexai.generative_models import GenerativeModel
from parser import detect_aaowner

model = GenerativeModel("gemini-1.5-pro")

def join_agent(di, eg):
    prompt = f"Compare JOIN logic:
{di}
vs
{eg}"
    return model.generate_content(prompt).text

def mapping_agent(di, eg):
    prompt = f"Compare mappings:
{di}
vs
{eg}"
    return model.generate_content(prompt).text

def rule_agent(di):
    issues = []
    if detect_aaowner(di) and "datepart" not in di.lower():
        issues.append("Missing datepart() for aaowner schema")
    return issues
