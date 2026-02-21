import winreg

def check_startup_registry():
    suspicious = []
    try:
        key = winreg.OpenKey(
            winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run"
        )
        i = 0
        while True:
            try:
                value = winreg.EnumValue(key, i)
                suspicious.append(value)
                i += 1
            except OSError:
                break
    except Exception:
        pass
    return suspicious
