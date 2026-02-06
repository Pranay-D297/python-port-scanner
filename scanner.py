import socket
import sys
from datetime import datetime

print("-" * 50)
print("Simple Python Port Scanner")
print("-" * 50)

target = input("Enter target IP or hostname: ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid hostname")
    sys.exit()

print(f"Scanning target: {target_ip}")
print("Scan started at:", datetime.now())
print("-" * 50)

for port in range(20, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((target_ip, port))

    if result == 0:
        try:
            service = socket.getservbyport(port)
        except:
            service = "unknown"

        print(f"Port {port} OPEN ({service})")

    s.close()

print("-" * 50)
print("Scan completed.")

