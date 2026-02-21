from utils import calculate_threat_score, log_event

def analyze(processes, connections, registry):
    score = calculate_threat_score(processes, connections, registry)
    if score > 60:
        log_event("HIGH RISK DETECTED")
        level = "HIGH"
    elif score > 30:
        log_event("MEDIUM RISK DETECTED")
        level = "MEDIUM"
    else:
        level = "LOW"
    return score, level
