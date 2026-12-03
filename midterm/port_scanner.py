import socket
import time
from datetime import datetime

# Only allow targets authorized by the assignment
ALLOWED_TARGETS = ["localhost", "127.0.0.1", "scanme.nmap.org"]


def main():
    print("Python TCP Port Scanner")
    print(f"Timestamp: {datetime.now()}")

    try:
        # Ask the user for the target and port range
        target = input("Enter target host: ").strip().lower()

        if target not in ALLOWED_TARGETS:
            print("Error: Target is not authorized.")
            return

        start_port = int(input("Enter starting port: "))
        end_port = int(input("Enter ending port: "))

        # Validate the port numbers
        if not 1 <= start_port <= end_port <= 65535:
            print("Error: Invalid port range.")
            return

        # Limit external scans to small port ranges
        if target == "scanme.nmap.org" and end_port - start_port + 1 > 10:
            print("Error: External scans are limited to 10 ports.")
            return

        # Resolve the hostname to an IPv4 address
        target_ip = socket.gethostbyname(target)

        print(f"\nScanning target: {target}")
        print(f"IP address: {target_ip}")
        print(f"Port range: {start_port}-{end_port}")
        print("-" * 40)

        start_time = time.perf_counter()
        open_ports = []

        # Scan each port individually
        for port in range(start_port, end_port + 1):

            # Create and automatically close each socket
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as scanner:
                scanner.settimeout(3)

                try:
                    scanner.connect((target_ip, port))
                    print(f"Port {port}: OPEN")
                    open_ports.append(port)

                except ConnectionRefusedError:
                    print(f"Port {port}: CLOSED")

                except TimeoutError:
                    print(f"Port {port}: TIMEOUT")

                except OSError as error:
                    print(f"Port {port}: Connection error - {error}")

            # Delay between attempts to avoid aggressive scanning
            time.sleep(0.5)

        elapsed_time = time.perf_counter() - start_time

        # Display the scan results
        print("-" * 40)
        print("Scan completed.")
        print(f"Ports scanned: {end_port - start_port + 1}")
        print(f"Open ports: {open_ports}")
        print(f"Scan duration: {elapsed_time:.2f} seconds")

    except ValueError:
        print("Error: Port numbers must be integers.")

    except socket.gaierror:
        print("Error: Unable to resolve target hostname.")

    except OSError as error:
        print(f"Network error: {error}")

    except KeyboardInterrupt:
        print("\nScan stopped by user.")


if __name__ == "__main__":
    main()