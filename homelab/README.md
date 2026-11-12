# 🖥️ Homelab

## Ziel
Eine sichere, isolierte Übungsumgebung zum Angreifen und Verteidigen.

## Geplanter Aufbau
| VM | Zweck |
|---|---|
| Kali Linux | Angreifer-Maschine |
| Metasploitable 2 / DVWA | Verwundbares Ziel |
| (später) pfSense | Firewall / Netzwerksegmentierung |
| (später) Wazuh / Splunk Free | SIEM, Logs auswerten |

## Netzwerk
Alle VMs in einem **Host-only / internen Netzwerk**, damit verwundbare Maschinen nicht am Internet hängen.

_Netzwerkdiagramm folgt (z. B. mit draw.io), Screenshots in [`screenshots/`](screenshots/)._

## Setup-Log
- [ ] VirtualBox installiert
- [ ] Kali eingerichtet
- [ ] Zielsystem eingerichtet
