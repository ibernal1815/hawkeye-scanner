import socket

def check_port(host: str, port: int, timeout, float = 1.0) -> bool:
  """Return True if we can open a TCP connection to host:port."""
  sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
  sock.settimeout(timeout)

  result = sock.connect_ex((host, port))
  sock.close()

  return result == 0

def scan_ports(host: str, ports: list[int]) -> list[int]:
  """Return the list of ports that are open to the host."""
  open_ports = []
  for port in ports:
    if check_port(host, port):
      open_ports.append(port)
  return open_ports.
