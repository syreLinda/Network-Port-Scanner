import socket

common_ports = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    135: "microsoft RPC",
    443: "HTTPS",
    445: "SMB",
    808: "HTTP Alternate"
}

print("NETWORK PORT SCANNER")
print("--------------------")

target = input("Enter an IP address to scan: ")

print(f"\nScanning {target}...\n")

for port in range(1, 1025):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        service = common_ports.get(port, "UnKnown service")
        print(f"Port {port}: OPEN - {service}")

    sock.close()

print("\nScan complete.")