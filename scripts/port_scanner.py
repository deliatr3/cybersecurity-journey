#!/usr/bin/env python3
"""Simple TCP port scanner for learning purposes.

Only use against your own or explicitly authorized systems!
Example: python3 port_scanner.py 127.0.0.1 1 1024
"""
import socket
import sys


def scan(host: str, start: int, end: int, timeout: float = 0.5) -> list[int]:
    open_ports = []
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                open_ports.append(port)
                print(f"[+] Port {port} is open")
    return open_ports


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(f"Usage: {sys.argv[0]} <host> <start_port> <end_port>")
        sys.exit(1)
    target, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print(f"Scanning {target} from port {first} to {last} ...")
    result = scan(target, first, last)
    print(f"Done. {len(result)} open port(s): {result}")
