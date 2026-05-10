# Syntecxhub CVE Scanner

A Python-based Vulnerability & CVE Scanner that performs:

- Port Scanning
- Service Detection
- Banner Grabbing
- CVE Lookup using the NVD API
- Severity Classification
- JSON Report Generation

---

# Features

- Nmap Integration
- Service & Version Detection
- Banner Grabbing
- CVE Intelligence Lookup
- Severity Detection
- Colored CLI Output
- ASCII Banner
- JSON Report Export
- Modular Project Structure

---

# Project Structure

```text
Syntecxhub_CVE_Scanner/
│
├── assets/
│   └── demo.png
│
├── core/
│   ├── scanner.py
│   ├── banner.py
│   ├── cve_lookup.py
│   └── reporter.py
│
├── reports/
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

# Demo

![Demo](assets/demo.png)

---

# Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Syntecxhub_CVE_Scanner.git
```

## Navigate to Project Folder

```bash
cd Syntecxhub_CVE_Scanner
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Requirements

- Python 3.x
- Nmap Installed

Download Nmap:

https://nmap.org/download.html

---

# Usage

Run the scanner:

```bash
python main.py
```

Example target:

```text
Enter Target IP/Domain: scanme.nmap.org
```

---

# Example Output

```text
[+] Scanning scanme.nmap.org...

[+] Checking Port 22
[+] Checking Port 80

+------+--------------+---------+----------------+----------+
| Port | Service      | Version | CVE            | Severity |
+------+--------------+---------+----------------+----------+
| 80   | Apache httpd | 2.4.7   | CVE-2021-44224 | HIGH    |
+------+--------------+---------+----------------+----------+
```

---

# Generated Reports

Scan reports are automatically saved inside:

```text
reports/
```

Example:

```text
report_20260510_224500.json
```

---

# Technologies Used

- Python
- Nmap
- Requests
- Colorama
- Tabulate
- NVD API

---

# Disclaimer

This project is developed for:

- Educational purposes
- Security research
- Authorized testing environments only

Do NOT scan systems without proper authorization.

---

# License

This project is licensed under the MIT License.

---

# Author

Ayush Kumar

Project Name:
Syntecxhub_CVE_Scanner
