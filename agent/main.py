from multi_agent import join_agent, mapping_agent, rule_agent

def analyze(di, eg):
    return {
        "join": join_agent(di, eg),
        "mapping": mapping_agent(di, eg),
        "rules": rule_agent(di)
    }
