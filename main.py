from scanner.port_scan import scan_ports

if __name__ == "__main__":
  host = "127.0.0.1"
  common_ports = [21, 22, 23, 25, 80, 135, 139, 443, 445, 3389]

print(f"Scanning {host}...")
open_ports = scan_ports(host, common_ports)

if open_ports:
  for port in open_ports:
    print(f" {port]/tcp OPEN")
else
  print(" No open ports found.")
