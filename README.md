# NETWORK-SCANNER
A Python-based network scanner using socket programming and Nmap for port scanning, banner grabbing, and OS detection.
# 🔍 Python Network Scanner

A Python-based network scanning tool that identifies open ports, performs banner grabbing, detects running services, and attempts operating system detection using Nmap.

## 🚀 Project Overview

The **Python Network Scanner** is a beginner-friendly cybersecurity project developed using Python. It combines socket programming and Nmap to inspect network ports and gather information about running services.

This project helped me understand network scanning, port detection, service identification, and basic network security concepts.

## ✨ Features

- **Port Scanning:** Identifies open TCP ports on a target IP address.
- **Banner Grabbing:** Attempts to retrieve service banners from open ports.
- **Service Detection:** Uses Nmap to identify running services.
- **Version Detection:** Attempts to identify service product names and versions.
- **OS Detection:** Attempts to identify the target operating system.
- **Scan Duration:** Calculates and displays the total scanning time.

## 🛠️ Technologies Used

- Python
- Socket Programming
- Nmap
- Python-nmap
- DateTime Module
- Ubuntu Linux

## 📋 Requirements

- Python 3
- Nmap
- Python-nmap library

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/JAYAVEL-CLOUD/NETWORK-SCANNER.git
```

**2. Navigate to the project directory**

```bash
cd NETWORK-SCANNER
```

**3. Install Nmap**

```bash
sudo apt update
sudo apt install nmap -y
```

**4. Create a virtual environment**

```bash
python3 -m venv venv
```

**5. Activate the virtual environment**

```bash
source venv/bin/activate
```

**6. Install the required Python library**

```bash
pip install python-nmap
```

## ▶️ How to Run

Run the scanner using:

```bash
sudo ./venv/bin/python network_scanner.py
```

Enter the following details when prompted:

- Target IP address
- Starting port
- Ending port

Example:

```text
Enter your own target IP (127.0.0.1 for this test): 127.0.0.1
Enter starting port: 1
Enter ending port: 1024
```

## 📸 Sample Output

```text
========== NETWORK SCANNER ==========

Scanning 127.0.0.1...
Checking ports 1 to 1024

[OPEN] Port 631

Open ports found: [631]

========== BANNER GRABBING ==========
[INFO] Could not grab banner from port 631

========== NMAP SCAN ==========

Host: 127.0.0.1
Status: up

Possible Operating System:
OS: Linux 5.0 - 6.2
Accuracy: 97%

Port: 631
State: open
Service: ipp
Product: CUPS
Version: 2.4

Scan completed in 19.45 seconds
=====================================
```

*Note: Sample results may vary depending on the target system and network configuration.*

## 🎯 Learning Outcomes

Through this project, I learned:

- Python socket programming.
- TCP port scanning.
- Basic network reconnaissance concepts.
- Banner grabbing techniques.
- Nmap integration with Python.
- Service and operating system detection.
- Working with Linux and the Ubuntu terminal.
- Managing and publishing projects using Git and GitHub.

## 🔐 Disclaimer

This project is developed for educational purposes only.

Use this tool only on your own devices, localhost, or networks for which you have explicit authorization.

Unauthorized scanning of networks or systems is not permitted.

## 👨‍💻 Author

**JAYAVEL-CLOUD**

GitHub: https://github.com/JAYAVEL-CLOUD

---

⭐ If you find this project useful, feel free to explore the repository!
