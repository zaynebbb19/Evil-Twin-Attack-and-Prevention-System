import subprocess
import time
import tkinter as tk
from tkinter import messagebox
import threading

TRUSTED_NETWORKS = [
    "eduroam",
    
]

def get_connected_network():
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True, text=True
        )
        for line in result.stdout.splitlines():
            if "SSID" in line and "BSSID" not in line:
                return line.split(":", 1)[-1].strip()
    except:
        return None

def is_trusted(ssid):
    return ssid in TRUSTED_NETWORKS

def close_all_browsers():
    """Force close all browsers"""
    browsers = [
        "chrome.exe",
        "firefox.exe",
        "msedge.exe",
        "opera.exe",
        "brave.exe"
    ]
    for browser in browsers:
        subprocess.run(
            ["taskkill", "/F", "/IM", browser],
            capture_output=True
        )

def block_portal():
    hosts_path = r"C:\Windows\System32\drivers\etc\hosts"
    CAPTIVE_PORTAL_DOMAINS = [
        "captive.apple.com",
        "connectivitycheck.gstatic.com",
        "clients3.google.com",
        "detectportal.firefox.com",
        "msftconnecttest.com",
        "login.hotspot.com",
        "192.168.1.1",
        "10.0.0.1",
    ]
    try:
        with open(hosts_path, "a") as f:
            f.write("\n# Rogue portal block\n")
            for domain in CAPTIVE_PORTAL_DOMAINS:
                f.write(f"0.0.0.0 {domain}\n")
        return True
    except PermissionError:
        return False

def show_warning_and_close(ssid):
    root = tk.Tk()
    root.withdraw()
    messagebox.showwarning(
        "🚨 Fake Portal Detected!",
        f"⚠️ WARNING!\n\n"
        f"Network: {ssid}\n\n"
        f"This is a FAKE hotspot portal.\n"
        f"Your browser will be closed now\n"
        f"to protect your credentials.\n\n"
        f"Click OK to close browser immediately."
    )
    # When user clicks OK → close all browsers
    close_all_browsers()
    root.destroy()

def monitor():
    warned = set()
    while True:
        ssid = get_connected_network()
        if ssid and not is_trusted(ssid) and ssid not in warned:
            warned.add(ssid)
            block_portal()
            threading.Thread(
                target=show_warning_and_close,
                args=(ssid,)
            ).start()
        time.sleep(10)

if __name__ == "__main__":
    print(" Portal Blocker Running...")
    print("   Browser will close automatically if fake portal detected.")
    print("   Press Ctrl+C to stop.\n")
    monitor()