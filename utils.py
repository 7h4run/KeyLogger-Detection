import datetime

def log_event(message):
    with open("security_log.txt", "a") as f:
        f.write(f"[{datetime.datetime.now()}] {message}\n")

def calculate_threat_score(suspicious_processes, suspicious_connections, suspicious_registry):
    score = 0
    score += len(suspicious_processes) * 20
    score += len(suspicious_connections) * 15
    score += len(suspicious_registry) * 25
    return min(score, 100)
