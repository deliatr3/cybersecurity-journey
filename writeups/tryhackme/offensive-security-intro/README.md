# Offensive Security Intro

| | |
|---|---|
| **Link** | https://tryhackme.com/room/offensivesecurityintro |
| **Path / Module** | Cyber Security 101 → Start Your Cyber Security Journey |
| **Difficulty** | Easy |
| **Date** | 2026-11-12 |
| **Topics** | Offensive security, web enumeration, Gobuster |

## 🎯 What is it about?
An introduction to offensive security: thinking like an attacker to find vulnerabilities before real attackers do. The room has you examine a deliberately insecure practice website (a fake bank) and find a hidden page.

## 🧠 What I learned
_✏️ Draft, please adjust/extend in your own words:_
- **Offensive vs. defensive security:** Offensive = attacking systems (with permission!) to find weaknesses. Defensive = detecting, preventing and responding to attacks.
- **Finding hidden pages (directory enumeration):** Websites often have pages that aren't linked anywhere. With a wordlist, you can automatically test which paths exist.
- **Why this is dangerous:** A "hidden" page is not a protected page. If it doesn't require a login, anyone can use it.
- **Careers:** Penetration tester, red teamer, security engineer.

## 🛠️ Important commands / tools
```bash
# Gobuster: tries paths from a wordlist against a website
gobuster dir -u http://<target-ip> -w <wordlist.txt>
#   dir  = directory/page search
#   -u   = target URL
#   -w   = wordlist with possible page names
```

## 🔍 Approach
1. Opened the practice website in the browser of the TryHackMe machine.
2. Used Gobuster to search for hidden pages.
3. Found a hidden admin page and exploited the vulnerability.

## 💡 What was difficult / what do I take away?
_✏️ Your own thoughts here._
