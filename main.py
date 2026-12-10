"""
Entry point for Hawkeye Scanner.

Currently runs a fixed scan against a hardcoded host and port list.
A command line interface for specifying the target and ports will
replace this once host discovery and concurrent scanning are in
place.
"""

from scanner import scan_ports

HOST = "127.0.0.1"
COMMON_PORTS = [21, 22, 23, 25, 80, 135, 139, 443, 445, 3389]


def main() -> None:
    print(f"Scanning {HOST}...")
    open_ports = scan_ports(HOST, COMMON_PORTS)

    if open_ports:
        for port in open_ports:
            print(f"  {port}/tcp OPEN")
    else:
        print("  No open ports found.")


if __name__ == "__main__":
    main()
