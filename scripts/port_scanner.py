#!/usr/bin/env python3
"""Einfacher TCP-Port-Scanner zu Lernzwecken.

Nur gegen eigene oder ausdrücklich erlaubte Systeme verwenden!
Beispiel: python3 port_scanner.py 127.0.0.1 1 1024
"""
import socket
import sys


def scan(host: str, start: int, end: int, timeout: float = 0.5) -> list[int]:
    offen = []
    for port in range(start, end + 1):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            if s.connect_ex((host, port)) == 0:
                offen.append(port)
                print(f"[+] Port {port} ist offen")
    return offen


if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(f"Nutzung: {sys.argv[0]} <host> <startport> <endport>")
        sys.exit(1)
    ziel, von, bis = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print(f"Scanne {ziel} von Port {von} bis {bis} ...")
    ergebnis = scan(ziel, von, bis)
    print(f"Fertig. {len(ergebnis)} offene Port(s): {ergebnis}")
