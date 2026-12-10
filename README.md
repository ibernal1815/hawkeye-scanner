# Hawkeye Scanner

A network security scanner built from the ground up in Python. The
goal is not to wrap nmap or another existing tool, but to understand
and implement each layer of network reconnaissance directly: raw
socket connections, host discovery, service identification, and
eventually a hardening advisory layer that turns findings into
specific recommendations, all exposed through a GUI.

## What it does right now

Given a host and a list of ports, it opens a raw TCP connection to
each one and reports which ports respond. This is the same underlying
technique behind a standard TCP connect scan, implemented directly
against Python's `socket` module rather than through a scanning
library.

## Usage

```
python main.py
```

By default it scans `127.0.0.1` against a short list of common ports
(FTP, SSH, HTTP, HTTPS, RDP, and a few others). Edit `host` and
`common_ports` in `main.py` to point it elsewhere.

## Project structure

```
scanner/
    port_scan.py    TCP connect scan logic
main.py             entry point
```

## Roadmap

Built incrementally, with each piece verified working before moving
to the next.

- [x] TCP connect scanning against a single host
- [ ] Concurrent scanning (currently checks ports one at a time)
- [ ] Host discovery across a subnet
- [ ] Service and version detection on open ports
- [ ] OS fingerprinting
- [ ] A hardening advisory layer: open ports, outdated services, and
      missing protections mapped to specific, actionable
      recommendations rather than a raw list of findings
- [ ] A GUI for running scans and reviewing results, including the
      hardening recommendations above

## Requirements

Python 3.10 or newer. No external dependencies yet.
