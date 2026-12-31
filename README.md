# Port Status Checker

## How to run
1. python port_checker.py
2. Enter host: 127.0.0.1 or scanme.nmap.org
3. Enter port or range (e.g. 20 to 25, max 100 ports)

## Sample Output
Port 8000: Open
Port 8001: Closed
Port 22: Closed
Port 80: Closed
Port 443: Closed

## Test
Start server: python -m http.server 8000
Then check port 8000 - it shows Open.
Stop server, check again - it shows Closed.

## Port Notes
Port 22 = SSH - secure remote login
Port 80 = HTTP - normal website
Port 443 = HTTPS - secure website

## Permission Note
Only scan your own computer (127.0.0.1) or scanme.nmap.org.
Never scan systems you do not own or have no permission to test.
