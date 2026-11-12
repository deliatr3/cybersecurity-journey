# Offensive Security Intro

| | |
|---|---|
| **Link** | https://tryhackme.com/room/offensivesecurityintro |
| **Pfad / Modul** | Cyber Security 101 → Start Your Cyber Security Journey |
| **Schwierigkeit** | Easy |
| **Datum** | 2026-11-12 |
| **Themen** | Offensive Security, Web-Enumeration, Gobuster |

## 🎯 Worum geht es?
Einführung in die offensive Security: Man denkt wie eine Angreiferin, um Schwachstellen zu finden, bevor es echte Angreifer tun. Im Raum wird eine absichtlich unsichere Übungs-Webseite (eine Fake-Bank) untersucht und eine versteckte Seite gefunden.

## 🧠 Was ich gelernt habe
_✏️ Entwurf, bitte in eigenen Worten ergänzen/anpassen:_
- **Offensive vs. defensive Security:** Offensiv = Systeme (mit Erlaubnis!) angreifen, um Lücken zu finden. Defensiv = Angriffe erkennen, verhindern und darauf reagieren.
- **Versteckte Seiten finden (Directory Enumeration):** Webseiten haben oft Seiten, die nirgends verlinkt sind. Mit einer Wortliste kann man automatisch ausprobieren, welche Pfade existieren.
- **Warum das gefährlich ist:** Eine „versteckte“ Seite ist nicht geschützt. Wenn sie keine Anmeldung verlangt, kann jeder sie benutzen.
- **Berufe:** Penetration Tester, Red Teamer, Security Engineer.

## 🛠️ Wichtige Befehle / Tools
```bash
# Gobuster: probiert Pfade aus einer Wortliste auf einer Webseite aus
gobuster dir -u http://<ziel-ip> -w <wortliste.txt>
#   dir  = Verzeichnis-/Seitensuche
#   -u   = Ziel-URL
#   -w   = Wortliste mit möglichen Seitennamen
```

## 🔍 Vorgehen
1. Übungs-Webseite im Browser der TryHackMe-Maschine geöffnet.
2. Mit Gobuster nach versteckten Seiten gesucht.
3. Eine versteckte Admin-Seite gefunden und die Schwachstelle ausgenutzt.

## 💡 Was war schwierig / was nehme ich mit?
_✏️ Deine eigenen Gedanken hier._
