# Port Status Checker

A Python tool to check if common ports are OPEN or CLOSED on a target host.
Built for VirtualWorks Lab - Cyber Security Internship.

## Features
- Scans 11 common ports at once: 21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080
- Shows service name for each port (e.g. 80 = HTTP, 443 = HTTPS)
- Option 1: Scan common ports
- Option 2: Scan custom ports entered by user
- Handles invalid host and timeout errors without crashing
- Saves result to report.txt

## Legal / Permission Note
Only scan your own system (127.0.0.1) or scanme.nmap.org.
Never scan systems you do not own or have no permission to test.

## How to Run
```bash
python port_checker.py
