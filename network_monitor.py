import psutil

def scan_network():
    suspicious = []
    for conn in psutil.net_connections(kind='inet'):
        try:
            if conn.status == "ESTABLISHED":
                if conn.raddr:
                    suspicious.append({
                        "local": conn.laddr,
                        "remote": conn.raddr,
                        "pid": conn.pid
                    })
        except:
            continue
    return suspicious
