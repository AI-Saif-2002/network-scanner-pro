# 🌐 NetWatch Pro

A modern Windows Network Monitoring Dashboard built with Python and Streamlit.

![Dashboard](assets/screenshots/dashboard.png)

---

## 🚀 Overview

NetWatch Pro is a lightweight network monitoring application designed for Windows systems. It provides real-time network statistics, active connection monitoring, device discovery, ping monitoring, and interface analysis through a clean and modern dashboard.

The project is built with Python and Streamlit and is designed for networking students, cybersecurity learners, and system administrators.

---

## ✨ Features

### 📊 Dashboard

* Local IP Address
* Public IP Address
* Hostname Detection
* Internet Status Monitoring
* Download Speed Monitoring
* Upload Speed Monitoring
* Total Download Statistics
* Total Upload Statistics

![Dashboard](assets/screenshots/dashboard.png)

---

### 🖥 Network Interfaces

* Display all active network adapters
* Interface IP Addresses
* Netmask Information
* Virtual Adapter Detection

![Interfaces](assets/screenshots/interfaces.png)

---

### 🔗 Active Connections Monitor

* Monitor active TCP connections
* Display Process Name
* Display PID
* Local Address Monitoring
* Remote Address Monitoring
* Connection State Tracking

![Connections](assets/screenshots/connections.png)

---

### 📡 Ping Monitor

* Monitor internet connectivity
* Google DNS Status
* Cloudflare DNS Status
* Website Reachability Check
* Real-time Availability Testing

![Ping Monitor](assets/screenshots/ping-monitor.png)

---

### 🔍 Connected Devices Scanner

* Scan Local Network Devices
* Discover Connected Hosts
* LAN Monitoring
* Device Detection

![Devices](assets/screenshots/devices.png)

---

## 🛠 Technologies Used

* Python
* Streamlit
* Pandas
* Psutil
* Socket
* Subprocess
* JSON
* CSV
* Networking APIs

---

## 📂 Project Structure

```text
network-monitor-pro/
│
├── app.py
├── core/
│   ├── connection_monitor.py
│   ├── network_stats.py
│   ├── ping_monitor.py
│   ├── device_scanner.py
│   └── report_manager.py
│
├── ui/
│   ├── dashboard.py
│   ├── devices.py
│   ├── reports.py
│   └── security.py
│
├── data/
├── reports/
├── assets/
│   └── screenshots/
│
└── README.md
```

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/AI-Saif-2002/network-monitor-pro.git
```

Move into the project directory:

```bash
cd network-monitor-pro
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 🎯 Use Cases

* Network Monitoring
* Home Network Analysis
* Educational Networking Labs
* Cybersecurity Learning
* Windows Network Diagnostics

---

## 🔮 Future Improvements

* Live Packet Capture
* Port Scanner
* Bandwidth History Charts
* PDF Report Export
* Email Alerts
* Device Vendor Identification
* Network Security Module

---

## 👨‍💻 Author

**Saif Mohammadi**

* Computer Science Student
* Python Developer
* Networking Enthusiast
* Cybersecurity Learner

GitHub: https://github.com/AI-Saif-2002

---

⭐ If you find this project useful, consider giving it a Star.
