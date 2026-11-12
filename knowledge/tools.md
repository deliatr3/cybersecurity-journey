# 🛠️ Tools

## In short
_Summarize in my own words._

_Topics still to come: Nmap, Burp Suite, Wireshark, Metasploit_

## Gobuster
Searches websites for **hidden pages and directories** by trying names from a wordlist (directory enumeration).

```bash
gobuster dir -u http://<target-ip> -w <wordlist.txt>
```
| Option | Meaning |
|---|---|
| `dir` | mode: search for directories/pages |
| `-u` | target URL |
| `-w` | wordlist |

## Learned in
- [TryHackMe: Offensive Security Intro](../writeups/tryhackme/offensive-security-intro/)
