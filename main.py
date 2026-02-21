import tkinter as tk
from process_monitor import scan_processes
from network_monitor import scan_network
from registry_checker import check_startup_registry
from threat_engine import analyze
from utils import log_event

def run_scan():
    processes = scan_processes()
    connections = scan_network()
    registry = check_startup_registry()

    score, level = analyze(processes, connections, registry)

    result_text.delete(1.0, tk.END)
    result_text.insert(tk.END, f"Threat Level: {level}\n")
    result_text.insert(tk.END, f"Threat Score: {score}/100\n\n")

    result_text.insert(tk.END, "Suspicious Processes:\n")
    for p in processes:
        result_text.insert(tk.END, f"{p}\n")

    result_text.insert(tk.END, "\nNetwork Connections:\n")
    for c in connections:
        result_text.insert(tk.END, f"{c}\n")

    result_text.insert(tk.END, "\nStartup Entries:\n")
    for r in registry:
        result_text.insert(tk.END, f"{r}\n")

    log_event("Scan completed")

root = tk.Tk()
root.title("SentinelKey - Keylogger Detection System")
root.geometry("700x500")

scan_button = tk.Button(root, text="Run Scan", command=run_scan)
scan_button.pack(pady=10)

result_text = tk.Text(root)
result_text.pack(expand=True, fill='both')

root.mainloop()
