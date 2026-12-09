
import socket
import nmap
from datetime import datetime


def port_scan(target, start_port, end_port):
    open_ports = []

    print(f"\nScanning {target}...")
    print(f"Checking ports {start_port} to {end_port}")

    for port in range(start_port, end_port + 1):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(0.5)
                result = sock.connect_ex((target, port))

                if result == 0:
                    open_ports.append(port)
                    print(f"[OPEN] Port {port}")

        except socket.error:
            continue

    return open_ports


def banner_grabbing(target, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(2)
            sock.connect((target, port))

            banner = sock.recv(1024).decode(errors="ignore")

            if banner:
                print(f"[BANNER] Port {port}: {banner.strip()}")
            else:
                print(f"[INFO] Port {port}: No banner received")

    except socket.error:
        print(f"[INFO] Could not grab banner from port {port}")


def nmap_scan(target, start_port, end_port):
    print("\n========== NMAP SCAN ==========")

    scanner = nmap.PortScanner()

    try:
        scanner.scan(
            target,
            f"{start_port}-{end_port}",
            arguments="-sV -O"
        )

        for host in scanner.all_hosts():
            print(f"\nHost: {host}")
            print("Status:", scanner[host].state())

            if scanner[host].get("osmatch"):
                print("\nPossible Operating System:")

                for os in scanner[host]["osmatch"]:
                    print("OS:", os["name"])
                    print("Accuracy:", os["accuracy"] + "%")
            else:
                print("\nOperating System could not be identified.")

            for protocol in scanner[host].all_protocols():
                ports = scanner[host][protocol].keys()

                for port in sorted(ports):
                    details = scanner[host][protocol][port]

                    print(f"\nPort: {port}")
                    print("State:", details["state"])
                    print("Service:", details["name"])
                    print("Product:", details.get("product", "Unknown"))
                    print("Version:", details.get("version", "Unknown"))

    except nmap.PortScannerError as error:
        print("Nmap error:", error)


def network_scan(target, start_port, end_port):
    start_time = datetime.now()

    print("\n========== NETWORK SCANNER ==========")

    open_ports = port_scan(target, start_port, end_port)

    if open_ports:
        print("\nOpen ports found:", open_ports)

        print("\n========== BANNER GRABBING ==========")

        for port in open_ports:
            banner_grabbing(target, port)

        nmap_scan(target, start_port, end_port)

    else:
        print("\nNo open ports found.")

    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()

    print(f"\nScan completed in {duration:.2f} seconds")
    print("=====================================")


if __name__ == "__main__":
    target = input("Enter your own target IP (127.0.0.1 for this test): ")
    start_port = int(input("Enter starting port: "))
    end_port = int(input("Enter ending port: "))

    network_scan(target, start_port, end_port)

