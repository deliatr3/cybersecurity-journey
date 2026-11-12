# 🖥️ Homelab

## Goal
A safe, isolated practice environment for attacking and defending.

## Planned setup
| VM | Purpose |
|---|---|
| Kali Linux | Attacker machine |
| Metasploitable 2 / DVWA | Vulnerable target |
| (later) pfSense | Firewall / network segmentation |
| (later) Wazuh / Splunk Free | SIEM, log analysis |

## Network
All VMs in a **host-only / internal network**, so vulnerable machines are not connected to the internet.

_Network diagram coming soon (e.g. with draw.io), screenshots in [`screenshots/`](screenshots/)._

## Setup log
- [ ] VirtualBox installed
- [ ] Kali set up
- [ ] Target system set up
