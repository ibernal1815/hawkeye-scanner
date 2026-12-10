"""
Core scanning logic for Hawkeye Scanner.

This package holds the actual network operations (port scanning now,
host discovery and service detection later). main.py is responsible
for wiring these together and handling user-facing output; this
package stays focused on doing the network work and returning plain
data structures.
"""

from .port_scan import check_port, scan_ports

__all__ = ["check_port", "scan_ports"]
