# VulnScope - Web-Based Vulnerability Scanner

## Overview

VulnScope is a web-based vulnerability assessment tool built with Python, Flask, and Nmap. It allows users to scan IP addresses or domain names through a simple web interface and identify open ports, running services, software versions, and basic security issues.

The project was developed to gain hands-on experience in network reconnaissance, vulnerability assessment, security automation, and web application development.

## Features

* IP Address and Domain Scanning
* Port Scanning using Nmap
* Service Enumeration
* Software Version Detection
* Basic Vulnerability Identification
* HTTP Security Header Analysis
* Interactive Web Interface
* Real-Time Scan Results

## Technologies Used

* Python
* Flask
* Nmap
* python-nmap
* Requests
* HTML
* CSS

## Project Structure

```text
vulnscan/
│
├── app.py
├── scanner.py
├── vuln_checker.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── venv/
```

## Installation

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/VulnScope.git
cd VulnScope
```

### Create a Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Install Nmap

#### Kali Linux

```bash
sudo apt update
sudo apt install nmap
```

#### Verify Installation

```bash
nmap --version
```

## Running the Application

Start the Flask server:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Example Usage

1. Enter an IP address or domain name.
2. Click **Scan**.
3. View:

   * Open Ports
   * Running Services
   * Software Versions
   * Security Findings
   * Severity Levels

## Learning Outcomes

This project helped develop practical skills in:

* Network Scanning
* Service Enumeration
* Vulnerability Assessment
* Python Development
* Flask Web Applications
* Security Automation
* Penetration Testing Fundamentals

## Disclaimer

This tool is intended for educational purposes and authorized security testing only. Always obtain proper permission before scanning systems that you do not own or manage.

## Author

**Fasal Souban**

Cybersecurity Enthusiast | Information Technology Student
