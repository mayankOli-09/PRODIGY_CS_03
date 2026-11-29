<div align="center">

# Packet Sniffer Tool

### Network Packet Capture & Analysis

**Capture. Analyze. Understand. — network traffic, ethically.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Scapy](https://img.shields.io/badge/Engine-Scapy-E34F26?style=for-the-badge)
![Npcap](https://img.shields.io/badge/Windows-Npcap-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white)
![Use](https://img.shields.io/badge/Use-Educational%20Only-2ea44f?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

`Packet Capture` · `Protocol Analysis` · `IP Tracking` · `Payload Preview` · `Network Monitoring` · `Ethical Learning`

[Features](#-key-features) · [Install](#%EF%B8%8F-installation) · [Usage](#-running-the-project) · [Examples](#-example-usage) · [Roadmap](#-future-improvements)

</div>

---

## Introduction

**Packet Sniffer Tool** is a Python-based educational networking tool that captures live network packets and analyzes them in real time. It shows source and destination IP addresses, protocols, ports, packet length, TCP flags, and a short payload preview.

It helps you understand how data travels across a network and how monitoring and cybersecurity tools inspect traffic.

> [!WARNING]
> **Use this tool only on networks and devices you own or have explicit permission to monitor.** Unauthorized packet capture may be illegal.

### What it analyzes

| | |
|---|---|
| 📍 Source & destination IPs | 🚩 TCP flags (SYN, ACK, PSH, FIN) |
| 🔢 Protocols (TCP, UDP, ICMP) | 📏 Packet length |
| 🔌 Source & destination ports | 📄 Payload preview (first 64 bytes) |
| 🎛️ Selectable network interface | 🔍 Protocol-based filtering |

---

## Key Features

| Feature | Description |
|---|---|
| 🌐 **Live Packet Capture** | Captures network packets in real time using Scapy |
| 📍 **IP Address Analysis** | Displays source and destination IP addresses |
| 🔢 **Protocol Detection** | Identifies TCP, UDP, ICMP, and other IP-based protocols |
| 🔌 **Port Information** | Shows source and destination ports for TCP and UDP packets |
| 📏 **Packet Size Analysis** | Displays the total size of each captured packet |
| 🚩 **TCP Flag Detection** | Shows connection flags such as SYN, ACK, PSH, and FIN |
| 📄 **Payload Preview** | Shows a limited, readable preview of packet payload data |
| 🎛️ **Interface Selection** | Lets you choose which network interface to monitor |
| 🔍 **Protocol Filtering** | Supports All, TCP, UDP, and ICMP traffic filters |
| 🛡️ **Ethical Use Notice** | Promotes responsible and authorized packet capture |

---

## Project Structure

```text
CS_03_packet_sniffer/
├── packet_sniffer.py      # Main packet capture and analysis program
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## Installation

**Prerequisites:** Python 3.8+, pip, and [Npcap](https://npcap.com/) (Windows only).

**1. Open the project folder**

```cmd
D:
cd "D:\College\Projects\PRODIGY_INTERNSHIP\CS_03_packet_sniffer"
```

**2. Install dependencies**

```cmd
python -m pip install scapy
```

Or use a `requirements.txt` containing `scapy`:

```cmd
python -m pip install -r requirements.txt
```

**3. Install Npcap (Windows)**

Download it from the official website: [https://npcap.com/](https://npcap.com/)

During installation, select:

```text
Install Npcap in WinPcap API-compatible Mode
```

> [!NOTE]
> Npcap is required on Windows because Scapy needs a packet-capture driver to access live network traffic.

---

## Running the Project

Open **Command Prompt as Administrator**, then run:

```cmd
python packet_sniffer.py
```

You will see:

```text
==============================================
       EDUCATIONAL PACKET SNIFFER TOOL
==============================================
Use only on authorized networks and devices.
This tool is intended for learning and analysis.
==============================================

Available Network Interfaces:
```

Select your active network interface (usually **Wi‑Fi**), then choose a protocol filter.

> [!NOTE]
> Administrator privileges are required to capture live packets.

---

## How It Works

```text
                     👤 USER
                        │
                        ▼
        ┌───────────────────────────────┐
        │  Select network interface +   │
        │  choose protocol filter       │
        └───────────────┬───────────────┘
                        │
                        ▼
          ┌───────────────────────────┐
          │ Capture network packets   │
          │ (Scapy + Npcap)           │
          └─────────────┬─────────────┘
                        ▼
          ┌───────────────────────────┐
          │ Analyze packet layers     │
          └─────────────┬─────────────┘
                        │
        ┌───────────────┼───────────────┐
        ▼               ▼               ▼
 ┌─────────────┐ ┌─────────────┐ ┌─────────────┐
 │ IP          │ │ Protocol    │ │ Payload     │
 │ addresses   │ │ info        │ │ data        │
 └──────┬──────┘ └──────┬──────┘ └──────┬──────┘
        └───────────────┼───────────────┘
                        ▼
          ┌───────────────────────────┐
          │ Display packet report     │
          └───────────────────────────┘
```

---

## Packet Information Displayed

| Field | Description |
|---|---|
| **Source IP** | IP address of the device that sent the packet |
| **Destination IP** | IP address of the device receiving the packet |
| **Protocol** | Network protocol such as TCP, UDP, or ICMP |
| **Source Port** | Port used by the sending application |
| **Destination Port** | Port used by the receiving application |
| **Packet Length** | Total size of the captured packet |
| **TCP Flags** | Connection-control flags such as SYN, ACK, PSH, and FIN |
| **Payload Preview** | First 64 readable bytes of packet data, if available |

---

## Protocol Filters

| Option | Filter | Use case |
|:---:|---|---|
| 1 | 🌍 All protocols | General network traffic analysis |
| 2 | 🔵 TCP only | Observe web, HTTPS, and other TCP-based communication |
| 3 | 🟣 UDP only | Observe DNS, streaming, and other UDP-based traffic |
| 4 | 🟠 ICMP only | Observe ping requests and replies |

---

## Test Cases

| Action | Expected result |
|---|---|
| Select Wi‑Fi interface | ✅ Captures normal internet traffic |
| Select TCP filter | ✅ Captures only TCP packets |
| Select UDP filter | ✅ Captures only UDP packets |
| Select ICMP filter | ✅ Captures ping requests and replies |
| Browse a website | ✅ Displays HTTP/HTTPS-related network packets |
| Run `ping google.com` | ✅ Displays ICMP packets |
| Select an inactive interface | ⚠️ May display no packets |

---

## Example Usage

### 🔵 TCP packet capture

```text
Select interface number: 1
Select protocol filter (1-4): 2
```

```text
======================================================================
PACKET CAPTURED
======================================================================
Source IP:        192.168.1.25
Destination IP:   142.250.183.14
IP Protocol:      6
Packet Length:    78 bytes
Protocol:         TCP
Source Port:      52344
Destination Port: 443
TCP Flags:        PA
Payload Preview:  No payload data
======================================================================
```

### 🟠 ICMP capture with `ping`

Select filter **4**, then in another terminal run:

```cmd
ping google.com
```

Echo requests and replies will appear in the capture output.

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Language** | Python 3.8+ |
| **Packet capture** | Scapy |
| **Windows packet driver** | Npcap |
| **Networking concepts** | TCP/IP, UDP, ICMP, ports, IP addressing |
| **Interface** | Command-line |
| **Output** | Terminal packet report |

---

## ⚠️ Ethical Use Guidelines

This tool is intended **only for educational and authorized use**.

- Use it only on your own home lab, virtual machine, or authorized test network.
- Do not use it on public Wi‑Fi, college networks, office networks, or other users' devices without permission.
- Do not capture, share, or store sensitive information such as passwords, tokens, or private messages.
- Do not use it for unauthorized surveillance or malicious activity.
- Always follow applicable laws, institutional policies, and ethical cybersecurity practices.

---

## Future Improvements

- Save captured packets as a PCAP file
- Add real-time packet counters
- Add protocol-wise traffic statistics
- Add domain-name resolution for IP addresses
- Add a graphical user interface
- Add advanced BPF filters
- Export packet analysis reports
- Detect suspicious traffic patterns

---

## Contributing

```bash
git checkout -b feature/your-feature-name
git commit -m "Add: your feature description"
git push origin feature/your-feature-name
# Then open a Pull Request 🎉
```

---

<div align="center">

⭐ **Star this repository if it helped you understand network traffic analysis!**

*Capture Responsibly · Analyze Ethically · Learn Deeply*

Made with ❤️ using **Python** · **Scapy** · **Networking Fundamentals**

</div>
