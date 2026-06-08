import subprocess
import time
import tkinter as tk
from tkinter import messagebox
import threading

TRUSTED_NETWORKS = [
    "eduroam",
    
]

SUSPICIOUS_KEYWORDS = [
    "free", "guest", "public", "open", "airport",
    "hotel", "cafe", "login", "captive", "connect"
]

def get_networks():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "networks", "mode=bssid"],
            capture_output=True, text=True
        )
        networks = []
        current = {}
        for line in result.stdout.splitlines():
            line = line.strip()
            if line.startswith("SSID") and "BSSID" not in line:
                if current:
                    networks.append(current)
                current = {
                    "ssid": line.split(":", 1)[-1].strip(),
                    "bssid": "",
                    "security": ""
                }
            elif "BSSID" in line:
                current["bssid"] = line.split(":", 1)[-1].strip()
            elif "Authentication" in line:
                current["security"] = line.split(":", 1)[-1].strip()
        if current:
            networks.append(current)
        return networks
    except:
        return []

def is_suspicious(net):
    ssid = net.get("ssid", "").lower()
    security = net.get("security", "").lower()
    reasons = []

    if "open" in security or "none" in security or security == "":
        reasons.append("No password required")

    for keyword in SUSPICIOUS_KEYWORDS:
        if keyword in ssid:
            reasons.append(f"Suspicious keyword in name: '{keyword}'")
            break

    if net.get("ssid") not in TRUSTED_NETWORKS:
        reasons.append("Not in your trusted networks list")

    return reasons

def show_popup(ssid, reasons):
    root = tk.Tk()
    root.withdraw()  # hide main window
    reason_text = "\n".join(f"• {r}" for r in reasons)
    message = (
        f"⚠️ WARNING: Suspicious Network Detected!\n\n"
        f"Network Name: {ssid}\n\n"
        f"Reasons:\n{reason_text}\n\n"
        f"❌ DO NOT connect to this network!\n"
        f"It may be a fake hotspot trying to steal your data."
    )
    messagebox.showwarning("Rogue Hotspot Alert!", message)
    root.destroy()

def scan_loop():
    warned = set()
    while True:
        networks = get_networks()
        for net in networks:
            ssid = net.get("ssid", "")
            bssid = net.get("bssid", "")
            reasons = is_suspicious(net)
            if reasons and bssid not in warned:
                warned.add(bssid)
                threading.Thread(
                    target=show_popup,
                    args=(ssid, reasons)
                ).start()
        time.sleep(15)

if __name__ == "__main__":
    print(" Rogue Hotspot Detector Running...")
    print("   You will see a pop-up if a suspicious network is nearby.")
    print("   Press Ctrl+C to stop.\n")
    scan_loop()