# 🛠️ Tools

## Kurz erklärt
_In eigenen Worten zusammenfassen._

_Themen, die hier noch reinkommen: Nmap, Burp Suite, Wireshark, Metasploit_

## Gobuster
Sucht auf Webseiten nach **versteckten Seiten und Ordnern**, indem es Namen aus einer Wortliste ausprobiert (Directory Enumeration).

```bash
gobuster dir -u http://<ziel-ip> -w <wortliste.txt>
```
| Option | Bedeutung |
|---|---|
| `dir` | Modus: Verzeichnisse/Seiten suchen |
| `-u` | Ziel-URL |
| `-w` | Wortliste |

## Gelernt in
- [TryHackMe: Offensive Security Intro](../writeups/tryhackme/offensive-security-intro/)
