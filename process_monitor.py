import psutil

SUSPICIOUS_KEYWORDS = [
    "keylog", "logger", "hook", "keyboard", "spy", "monitor"
]

def scan_processes():
    suspicious = []
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            name = proc.info['name'].lower()
            for keyword in SUSPICIOUS_KEYWORDS:
                if keyword in name:
                    suspicious.append(proc.info)
        except:
            continue
    return suspicious
