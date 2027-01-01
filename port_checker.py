# Port Status Checker - by Victor Osung
# VirtualWorks Lab - Cyber Security Internship
# PERMISSION NOTE: Only scan your own system (127.0.0.1)
# or scanme.nmap.org which Nmap allows for practice.
# Never scan systems you do not own or have no permission to test.

import socket
from datetime import datetime

# Common ports + service names
COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-Proxy"
}

def check_port(host, port, timeout=1):
    """Check one port, return Open / Closed / Error"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(timeout)
        result = s.connect_ex((host, port))
        s.close()
        if result == 0:
            return "OPEN"
        else:
            return "CLOSED"
    except socket.gaierror:
        return "ERROR: Host name cannot be resolved"
    except Exception as e:
        return f"ERROR: {e}"

def scan_ports(host, ports):
    print(f"\n=== Port Status Checker ===")
    print(f"Target: {host}")
    print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Scanning {len(ports)} ports...\n")
    print(f"{'PORT':<8} {'SERVICE':<12} {'STATUS'}")
    print("-" * 35)

    results = []
    open_count = 0

    for port in ports:
        service = COMMON_PORTS.get(port, "Unknown")
        status = check_port(host, port)
        print(f"{port:<8} {service:<12} {status}")
        results.append((port, service, status))
        if status == "OPEN":
            open_count += 1

    print("-" * 35)
    print(f"Summary: {open_count} open / {len(ports)-open_count} closed out of {len(ports)} ports")

    # Save report
    with open("report.txt", "w") as f:
        f.write(f"Port Scan Report - {host} - {datetime.now()}\n\n")
        for port, service, status in results:
            f.write(f"Port {port} ({service}): {status}\n")
        f.write(f"\nSummary: {open_count} open / {len(ports)-open_count} closed\n")
    print("\nReport saved to report.txt")
    return results

if __name__ == "__main__":
    print("=== Port Status Checker ===")
    print("Only scan 127.0.0.1 or scanme.nmap.org")
    host = input("Enter host/IP [default 127.0.0.1]: ").strip() or "127.0.0.1"

    print("\n1. Scan common ports (11 ports)")
    print("2. Scan custom ports (e.g. 80,443,8080)")
    choice = input("Choose 1 or 2 [default 1]: ").strip() or "1"

    if choice == "2":
        raw = input("Enter ports separated by comma: ")
        try:
            ports = [int(p.strip()) for p in raw.split(",") if p.strip().isdigit()]
            if not ports:
                ports = list(COMMON_PORTS.keys())
        except:
            ports = list(COMMON_PORTS.keys())
    else:
        ports = list(COMMON_PORTS.keys())

    scan_ports(host, ports)
