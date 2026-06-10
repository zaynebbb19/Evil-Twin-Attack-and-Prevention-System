<div align="center">

# Evil Twin Attack and Prevention System

### A Hardware-Software Network Security Project

---

| Team Member | Registration No. |
|-------------|-----------------|
| Zainab Zahid | 2024-CS-124 |
| Eraj Hamid | 2024-CS-142 |
| Maryam Fayyaz | 2024-CS-154 |
| Aiman Tariq | 2024-CS-160 |
| Fatima Saboor | 2024-CS-164 |

</div>

---

## Table of Contents

1. [Overview](#overview)
2. [What is an Evil Twin Attack?](#what-is-an-evil-twin-attack)
3. [Project Architecture](#project-architecture)
4. [Repository Structure](#repository-structure)
5. [Hardware & Software Requirements](#hardware--software-requirements)
6. [Installation & Setup](#installation--setup)
7. [Module 1 — Attack Simulation (ESP32)](#module-1--attack-simulation-esp32)
8. [Module 2 — Rogue Hotspot Detector](#module-2--rogue-hotspot-detector)
9. [Module 3 — Captive Portal Blocker](#module-3--captive-portal-blocker)
10. [Testing & Results](#testing--results)
11. [Ethical Statement & Disclaimer](#ethical-statement--disclaimer)

---

## Overview

This project presents a complete, end-to-end demonstration of an **Evil Twin Wi-Fi Attack** and its corresponding **active prevention system**, developed as part of the Information Security lab course at UET Lahore.

The system is divided into two sides:

- **Offensive (Attack Simulation):** An **ESP32 microcontroller** is programmed to broadcast a rogue open Wi-Fi access point. Any device that connects is automatically redirected — via DNS spoofing — to a professionally designed fake captive portal that silently captures email addresses, passwords, and OTP codes.

- **Defensive (Prevention System):** Two Python scripts run on Windows to scan nearby networks for suspicious activity, block captive portal redirections at the OS level, and forcefully close browsers to prevent credential theft.

The project was built, tested, and demonstrated entirely within a controlled lab environment. No real users or credentials were involved at any stage.

| Attribute | Detail |
|-----------|--------|
| Project Type | Hardware + Software — Network Security |
| Hardware | ESP32 Microcontroller, Laptop |
| Firmware Language | C++ (Arduino Framework) |
| Prevention Language | Python 3.x |
| Tools | Arduino IDE 1.8.19, Kali Linux 2025.2 (VMware), Python tkinter |
| Test Environment | Controlled lab — dummy credentials only |

---

## What is an Evil Twin Attack?

An **Evil Twin Attack** is a wireless network attack in which an adversary creates a rogue Wi-Fi access point that mimics a legitimate network by broadcasting the same SSID. Victims' devices — especially those configured to auto-connect — join the fake network, after which the attacker can:

- Intercept all unencrypted network traffic
- Serve a fake login page (captive portal) to harvest credentials
- Capture OTP / 2FA codes by simulating a verification flow
- Perform Man-in-the-Middle (MitM) attacks on HTTP sessions

### Attack Flow

```
Step 1:  Attacker programs ESP32 to broadcast "Free-WiFi" (open, no password)

Step 2:  Victim's device detects the stronger/open signal and connects

Step 3:  DNS server on ESP32 resolves ALL domains → 192.168.4.1 (wildcard spoofing)
         dnsServer.start(53, "*", IP);

Step 4:  Victim's browser auto-opens the fake "Citizen WiFi Portal" login page

Step 5:  Victim enters email + password → silently POSTed to /login endpoint

Step 6:  OTP verification screen appears → victim enters 6-digit code → POSTed to /otp

Step 7:  "Access Granted" success page shown — victim remains unaware of the breach

Step 8:  Credentials and OTP appear in real time on the attacker's Serial Monitor
```

### Data Targeted

| Data Type | Capture Method |
|-----------|---------------|
| Email address & password | HTTP POST to `/login` endpoint |
| OTP / 2FA code | HTTP POST to `/otp` endpoint |
| Browsing history & session cookies | Passively routed through ESP32 |
| Any HTTP traffic | DNS wildcard redirect via port 53 |

---

## Project Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     ATTACK SIDE                          │
│                                                         │
│   ESP32 Microcontroller                                 │
│   ├── WiFi.h       →  Broadcasts "Free-WiFi" (AP mode) │
│   ├── DNSServer.h  →  Wildcard DNS: * → 192.168.4.1    │
│   └── WebServer.h  →  Serves captive portal on port 80  │
│                                                         │
│   Captive Portal (HTML/CSS embedded in firmware)        │
│   ├── /            →  Government-style login page       │
│   ├── /login       →  Captures email + password (POST)  │
│   ├── /otp         →  Captures 6-digit OTP (POST)       │
│   └── /success     →  "Access Granted" page             │
│                                                         │
│   Serial Monitor   →  Real-time credential output       │
└─────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────┐
│                   PREVENTION SIDE                        │
│                                                         │
│   rogueHotspot.py  (Passive Scanner)                    │
│   ├── netsh wlan show networks mode=bssid               │
│   ├── Flags open networks, suspicious SSID keywords     │
│   ├── Compares against TRUSTED_NETWORKS whitelist        │
│   └── tkinter popup alert on detection (every 15s)     │
│                                                         │
│   roguePortal.py   (Active Blocker)                     │
│   ├── netsh wlan show interfaces → reads connected SSID │
│   ├── Checks SSID against TRUSTED_NETWORKS              │
│   ├── Appends captive portal domains to hosts file      │
│   ├── Force-closes Chrome, Firefox, Edge, Opera, Brave  │
│   └── tkinter warning popup (every 10s)                 │
└─────────────────────────────────────────────────────────┘
```

---

## Repository Structure

```
Evil-Twin-Attack-and-Prevention-System/
│
├── Evil-Twin-Attack-and-Prevention-System.ino    # ESP32 firmware
│                                                  # Rogue AP + DNS server + captive portal
│
├── rogueHotspot.py                               # Prevention Script 1
│                                                  # Scans nearby networks, flags suspicious ones
│
└── roguePortal.py                                # Prevention Script 2
                                                   # Monitors active connection, blocks fake portals
```

---

## Hardware & Software Requirements

### Hardware

| Component | Role |
|-----------|------|
| ESP32 Microcontroller | Rogue access point — broadcasts fake Wi-Fi and serves captive portal |
| Laptop | Development environment, Serial Monitor, prevention scripts |
| USB Cable | Firmware upload and serial communication |
| VMware + Kali Linux | Optional — for extended network analysis with aircrack-ng tools |

### Software

| Tool | Version | Purpose |
|------|---------|---------|
| Arduino IDE | 1.8.19 | ESP32 firmware development and upload |
| ESP32 Arduino Core | Latest | `WiFi.h`, `WebServer.h`, `DNSServer.h` libraries |
| Python | 3.x | Prevention scripts |
| tkinter | Built-in | GUI warning popups |
| Kali Linux | 2025.2 | Optional — network security testing in VMware |

### Python Dependencies

The prevention scripts use only Python standard library modules — no pip install required:

```
subprocess   (built-in) — runs netsh commands to scan Wi-Fi
tkinter      (built-in) — displays GUI alert popups
threading    (built-in) — non-blocking popup windows
time         (built-in) — scan interval timing
```

---

## Installation & Setup

### Step 1 — Add ESP32 Board to Arduino IDE

1. Open Arduino IDE → **File → Preferences**
2. Add the following URL to *Additional Boards Manager URLs*:
   ```
   https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json
   ```
3. Go to **Tools → Board → Boards Manager**, search `esp32`, and install

### Step 2 — Configure Board Settings

| Setting | Value |
|---------|-------|
| Board | ESP32 Dev Module |
| Port | `/dev/ttyUSB0` (Linux) or `COMx` (Windows) |
| Baud Rate | 115200 |
| Upload Speed | 921600 |

### Step 3 — Clone the Repository

```bash
git clone https://github.com/zaynebbb19/Evil-Twin-Attack-and-Prevention-System.git
cd Evil-Twin-Attack-and-Prevention-System
```

### Step 4 — Upload Firmware

1. Open `Evil-Twin-Attack-and-Prevention-System.ino` in Arduino IDE
2. Connect ESP32 via USB
3. Select the correct board and port
4. Click **Upload**
5. Open **Serial Monitor** at `115200` baud

### Step 5 — Run Prevention Scripts (Windows)

```bash
# Script 1 — run as standard user
python rogueHotspot.py

# Script 2 — must run as Administrator (writes to hosts file)
python roguePortal.py
```

---

## Module 1 — Attack Simulation (ESP32)

**File:** `Evil-Twin-Attack-and-Prevention-System.ino`

### What It Does

The ESP32 firmware implements a fully functional rogue access point with three components running simultaneously:

| Component | Library | Function |
|-----------|---------|----------|
| Access Point | `WiFi.h` | Broadcasts `Free-WiFi` as an open (passwordless) network |
| DNS Server | `DNSServer.h` | Wildcard rule resolves all domains to `192.168.4.1` |
| Web Server | `WebServer.h` | Serves the captive portal and handles credential POST requests |

### DNS Spoofing Mechanism

```cpp
dnsServer.start(53, "*", IP);
```

The wildcard `"*"` means every DNS query — regardless of domain — is answered with the ESP32's own IP address (`192.168.4.1`). When the victim's browser attempts to load any website, it receives the fake login page instead.

### Captive Portal Design

The portal is designed to resemble an official government Wi-Fi authentication page to maximise believability:

- Dark green colour scheme (`#01411C`) matching official government portals
- **"National WiFi Access Portal"** branding with a government building icon
- **"Citizen WiFi Portal"** card with a globe icon
- Email and password fields with styled validation
- OTP verification screen — 6 individual digit input boxes with auto-focus
- *"Verification code has been sent to your email"* message for realism
- **"Access Granted"** success page shown after credential and OTP submission

### Credential Capture

```
POST /login  →  { email, pass }   →  printed to Serial Monitor
POST /otp    →  { otp, email }    →  printed to Serial Monitor
```

**Serial Monitor output when credentials are captured:**

```
=== CREDENTIALS CAPTURED ===
Email: victim@gmail.com
Pass:  mypassword123
============================

=== OTP CAPTURED ===
OTP:   847291
Email: victim@gmail.com
====================
```

---

## Module 2 — Rogue Hotspot Detector

**File:** `rogueHotspot.py`

### What It Does

A passive background scanner that continuously monitors nearby Wi-Fi networks for signs of a rogue access point and alerts the user via a GUI popup before they connect.

### Detection Logic

The script uses `netsh wlan show networks mode=bssid` to enumerate all visible networks and applies three independent checks:

| Check | Condition | Flag Reason |
|-------|-----------|-------------|
| Security | Authentication is `Open` or `None` | `"No password required"` |
| SSID Keywords | Name contains: `free`, `guest`, `public`, `open`, `airport`, `hotel`, `cafe`, `login`, `captive`, `connect` | `"Suspicious keyword in name: '...'"` |
| Whitelist | SSID not in `TRUSTED_NETWORKS` list | `"Not in your trusted networks list"` |

A network is flagged if **any** of these conditions are met.

### Configuration

Edit the trusted networks list at the top of `rogueHotspot.py`:

```python
TRUSTED_NETWORKS = [
    "eduroam",
    "YourHomeSSID",        # add your known-safe networks here
    "OfficeNetwork",
]
```

### Alert Behaviour

- Scans every **15 seconds**
- Each unique BSSID is only warned about **once per session** (no repeated popups)
- Warning popup runs in a separate thread — the scanner continues in the background
- Popup message includes network name and all flagged reasons

---

## Module 3 — Captive Portal Blocker

**File:** `roguePortal.py`

### What It Does

An active defence script that monitors the device's **currently connected** Wi-Fi network. If the connection is to an untrusted SSID, it immediately blocks captive portal domains and force-closes all browsers to prevent credential submission.

> **Requires Administrator privileges** — the script writes to `C:\Windows\System32\drivers\etc\hosts`

### Configuration

```python
TRUSTED_NETWORKS = [
    "eduroam",
    "YourHomeSSID",    # add your known-safe networks here
]
```

### Blocking Mechanism

When an untrusted connection is detected, the script appends the following entries to the system hosts file, routing portal detection domains to `0.0.0.0` (unreachable):

```
0.0.0.0 captive.apple.com
0.0.0.0 connectivitycheck.gstatic.com
0.0.0.0 clients3.google.com
0.0.0.0 detectportal.firefox.com
0.0.0.0 msftconnecttest.com
0.0.0.0 login.hotspot.com
0.0.0.0 192.168.1.1
0.0.0.0 10.0.0.1
```

### Browser Termination

After blocking portal domains, the script force-kills the following browser processes:

```
chrome.exe  |  firefox.exe  |  msedge.exe  |  opera.exe  |  brave.exe
```

This prevents any open browser session from submitting a form to the fake portal before the user sees the warning.

### Behaviour Summary

- Checks connected SSID every **10 seconds**
- Each untrusted SSID is acted on **once per session**
- Portal domains are blocked → browser is closed → warning popup is displayed
- User must click **OK** to dismiss the warning

---

## Testing & Results

All tests were performed in a controlled lab environment. All credentials used were dummy/test data created for demonstration only.

### Test Environment

| Component | Details |
|-----------|---------|
| Rogue AP Device | ESP32 Dev Module |
| Victim Devices | Android smartphone, iOS device |
| Monitor | Laptop with Arduino IDE Serial Monitor |
| Prevention OS | Windows (for netsh-based scripts) |

### Test Cases

| # | Test Case | Expected Result | Actual Result | Status |
|---|-----------|----------------|---------------|--------|
| 1 | ESP32 broadcasts Free-WiFi | Network visible on victim's phone | Appeared instantly | ✅ Pass |
| 2 | Victim's phone connects to Free-WiFi | Captive portal opens automatically | Portal auto-opened on both Android and iOS | ✅ Pass |
| 3 | Victim submits email and password | Credentials appear in Serial Monitor | Captured within 1–2 seconds | ✅ Pass |
| 4 | OTP verification screen | 6-digit input screen displayed | Screen displayed correctly with auto-focus | ✅ Pass |
| 5 | Victim enters OTP | OTP logged in Serial Monitor | Logged successfully with associated email | ✅ Pass |
| 6 | Prevention alert triggers | Warning popup shown | Alert displayed with correct reasons | ✅ Pass |

### Key Observations

- The ESP32 created a convincing open network with zero client-side configuration required
- Both Android and iOS devices triggered the captive portal **automatically** upon connection
- The government-style portal design significantly increased believability during demonstration
- Credentials appeared in Serial Monitor within **1–2 seconds** of form submission
- The OTP flow added a realistic second factor, demonstrating how even 2FA codes can be phished
- The prevention system successfully identified the rogue AP during all test runs

---

## Ethical Statement & Disclaimer

This project is **purely educational**. It was developed and tested in a controlled academic lab under the direct supervision of Mr. Kamran Mustafa at the University of Engineering and Technology, Lahore.

**This project strictly complies with the following ethical guidelines:**

- No real users were targeted, harmed, or deceived at any point
- No real credentials, emails, or personal data were collected or stored
- All credentials used during testing were dummy data created by the project team
- The attack was demonstrated exclusively on devices owned by the project members
- Prevention countermeasures are presented alongside every offensive technique
- The project's purpose is to raise awareness about public Wi-Fi security risks

> **This project must not be deployed, replicated, or used in any setting outside an authorised academic or security research environment. Deploying this system against real users or networks without explicit written permission constitutes a criminal offence under Pakistan's Prevention of Electronic Crimes Act (PECA) 2016 and relevant international law.**

---

## Real-World Defence Recommendations

| Recommendation | Reason |
|----------------|--------|
| Avoid open/passwordless public Wi-Fi | Open networks are the primary vector for Evil Twin attacks |
| Verify BSSID before connecting on sensitive networks | Same SSID with different MAC = likely rogue AP |
| Always use a VPN on public Wi-Fi | Encrypts traffic even if connected to a rogue AP |
| Only use HTTPS websites; distrust certificate warnings | Prevents plaintext credential interception |
| Disable auto-connect to open networks | Prevents silent, automatic connection to rogue APs |
| Use WPA3 or 802.1X / EAP for enterprise networks | Mutual authentication defeats rogue AP spoofing |

---

<div align="center">

**Department of Computer Science — University of Engineering and Technology, Lahore**  
CSC201L Information Security (Lab) · Session 2024–2028

</div>
