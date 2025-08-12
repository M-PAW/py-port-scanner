import socket
import sys
import pyfiglet
from datetime import datetime

banner = pyfiglet.figlet_format("Py-Port Scanner")
#print(banner)

print(f"\n{banner}\n")

target = input("Please enter the a host to scan << ")
host = socket.gethostbyname(target)

ports_closed = 0
ports_open = 0
#open_port_list = []
#print(f"\nTarget: {target}")
#print(f"Host: {host}\n")

print("\nScanning...\n")

for port in range(1,1025):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(.055)
    #print(f"Scanning port {port}...")

    result = sock.connect_ex((host, port))
    if result == 0:
        ports_open += 1
        if(len(str(port)) < 3):
            print(f"     {port} - Open")
        else:
            print(f"    {port} - Open")
    else:
        ports_closed += 1
        #print(f"Port No: {port} Closed")

print(f"\n[ {ports_open} OPEN | {ports_closed} Closed ]\n")