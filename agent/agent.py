from google.adk import Agent, Tool
from agent.tools import parse_sas, validate_rules, compare_code, suggest_fix

sas_agent = Agent(
    name="sas-agent",
    model="gemini-1.5-pro",
    tools=[
        Tool(parse_sas),
        Tool(validate_rules),
        Tool(compare_code),
        Tool(suggest_fix),
    ],
)
