# Offensive Security Intro

| | |
|---|---|
| **Link** | https://tryhackme.com/room/offensivesecurityintro |
| **Pfad / Modul** | Cyber Security 101 → Start Your Cyber Security Journey |
| **Schwierigkeit** | Easy |
| **Datum** | 12.11.2026 |
| **Themen** | Offensive Security |

## 🎯 Worum geht es?
Einführung in die offensive Security: Man denkt wie eine Angreiferin, um Schwachstellen zu finden, bevor es echte Angreifer tun.

## 🧠 Was ich gelernt habe
_✏️ Entwurf, bitte in eigenen Worten ergänzen/anpassen:_
- **Offensive vs. defensive Security:** Offensiv = Systeme (mit Erlaubnis!) angreifen, um Lücken zu finden. Defensiv = Angriffe erkennen, verhindern und darauf reagieren.

Eine häufige Sache, nach der Hacker auf einer Website suchen, sind Seiten, die nicht verlinkt sind. Hacker interessieren sich für diese versteckten Seiten, da sie oft zu sensiblen Seiten oder Informationen führen können, die die Organisation uns eigentlich nicht zeigen wollte.

Wir können gängige Cybersicherheits-Tools nutzen, um diese Seiten zu finden, indem wir gängige Wörter und Ausdrücke wie „login“, „admin“ usw. verwenden. Eines dieser Tools ist dirb, das im Terminal verwendet werden kann. 

Das Terminal dient zur Interaktion mit dem Gerät und den Cybersicherheitstools und sieht auf dem System etwa so aus: 

Im Terminal wird „dirb“ verwendet, indem man den Befehl und die zu testende URL eingibt.

Beispiel: dirb http://example.com


## 🛠️ Wichtige Befehle / Tools
_✏️ Trag hier die Befehle oder Tools ein, die du im Raum wirklich benutzt hast (falls es welche gab)._
```bash
dirb http://zielseite -> sucht nach versteckten Seiten und Ordner einer Webseite 
```

## 🔍 Vorgehen

1. Think like a Hacker -> Ich musste erst zwischen zwei Personas entscheiden, welche Offensiv ist
2. Starting the Lab -> auf einer FakeBank Seite musste ich die Kontonummer des Fake-Kontos angeben
3. Find the hidden pages -> musste mit dem Befehl dirb nach versteckten Seiten suchen
4. Attack the admin page -> Zugriff auf eine verstecke Seite verschaffen und einen Fake-Bankübertrag machen

## 💡 Was war schwierig / was nehme ich mit?
Ich kannte den dirb Befehl nicht, und das ist sicherlich etwas was ich mitnehme aus meinem ersten Modul
