from agent.agent import sas_agent

def run_agent(di, eg):
    prompt = f"""
Validate SAS migration.

SAS DI:
{di}

SAS EG:
{eg}
"""
    return sas_agent.run(prompt)
