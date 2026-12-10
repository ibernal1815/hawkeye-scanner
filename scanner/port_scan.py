"""
TCP connect scanning.

A TCP connect scan works by attempting a full three-way handshake
with a target port. If the handshake completes, the port is open. If
the connection is actively refused, the port is closed. If nothing
comes back before the timeout, the port is most likely being
filtered by a firewall.
"""

import socket


def check_port(host: str, port: int, timeout: float = 1.0) -> bool:
    """
    Attempt a TCP connection to host:port.

    Returns True if the connection succeeds (port is open), False
    otherwise (closed or filtered). Uses connect_ex rather than
    connect so a refused or timed-out connection is reported as a
    return value instead of raising an exception, which matters once
    this is called in a loop over many ports.
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)

    result = sock.connect_ex((host, port))
    sock.close()

    return result == 0


def scan_ports(host: str, ports: list[int]) -> list[int]:
    """
    Check a list of ports on host and return the ones that are open.

    Checks are performed sequentially. This is the straightforward,
    correct version; a concurrent version that checks multiple ports
    at once is the next step once this one is confirmed working.
    """
    open_ports = []
    for port in ports:
        if check_port(host, port):
            open_ports.append(port)
    return open_ports
