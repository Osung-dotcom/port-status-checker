# Port Status Checker - by Victor Osung
# VirtualWorks Lab - Cyber Security Internship
# PERMISSION NOTE: Only scan your own computer (127.0.0.1)
# or scanme.nmap.org which Nmap allows for practice.
# Never scan systems you do not own or have no permission to test.

import socket

def check_port(host, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)
        result = s.connect_ex((host, port))
        s.close()
        if result == 0:
            return "Open"
        else:
            return "Closed"
    except socket.gaierror:
        return "Error: Host name cannot be resolved"
    except Exception as e:
        return f"Error: {e}"

print("=== Port Status Checker ===")
print("Only scan 127.0.0.1 or scanme.nmap.org")
print("Ports: 22=SSH, 80=HTTP, 443=HTTPS\n")

host = input("Enter host (127.0.0.1 or scanme.nmap.org): ").strip()
if not host:
    host = "127.0.0.1"

choice = input("Check single port or range? Type 1 for single, 2 for range: ")

if choice == "2":
    start = int(input("Enter start port (e.g. 20): "))
    end = int(input("Enter end port (e.g. 25): "))
    if end - start > 100:
        print("Range too big. Max 100 ports.")
    else:
        for port in range(start, end + 1):
            status = check_port(host, port)
            print(f"Port {port}: {status}")
else:
    port = int(input("Enter port (e.g. 8000): "))
    status = check_port(host, port)
    print(f"Port {port}: {status}")

print("\n--- Port Notes ---")
print("Port 22 = SSH - secure remote login")
print("Port 80 = HTTP - normal website")
print("Port 443 = HTTPS - secure website")
