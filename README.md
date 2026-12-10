# Hawkeye Scanner

A TCP port scanner built from scratch in Python to understand how
network scanning tools work at the socket level, rather than relying
on a library that does it for me.

## What it does right now

Given a host and a list of ports, it attempts a TCP connection to each
one and reports which ports respond. This is the same basic technique
tools like nmap use for a TCP connect scan, just without the
optimizations.

## Usage

```
python main.py
```

By default it scans `127.0.0.1` against a short list of common ports
(FTP, SSH, HTTP, HTTPS, RDP, and a few others). Edit the `host` and
`common_ports` values in `main.py` to scan something else.

## Project structure

```
scanner/
    port_scan.py    TCP connect scan logic
main.py             entry point
```

## In progress

This is being built incrementally. Planned next:

- Concurrent scanning (currently checks ports one at a time, which is
  slow against a long port list)
- Host discovery across a subnet, not just a single IP
- A command line interface for setting the target and port range
  without editing the source

## Requirements

Python 3.10 or newer. No external dependencies yet.
