# Search Skills

| | |
|---|---|
| **Link** | _✏️ Link zum Raum einfügen_ |
| **Pfad / Modul** | Pre Security → _✏️ Modul_ |
| **Schwierigkeit** | _✏️ Easy / Medium / Hard_ |
| **Datum** | 2026-11-13 |
| **Themen** | Recherche, Shodan, VirusTotal, CVE, Dokumentation, GitHub |

## 🎯 Worum geht es?
Wie man in der Cyber Security gezielt recherchiert: Welche Suchmaschinen und Datenbanken es speziell für Security gibt, wie man Schwachstellen nachschlägt und wo man verlässliche Infos zu Tools findet.

## 🧠 Was ich gelernt habe

### 🌐 Shodan: Suchmaschine für Geräte im Internet
- Shodan scannt laufend das ganze Internet und findet alles mit einer öffentlichen Netzwerkverbindung: Router, Industrieanlagen, Verkehrskameras, Server usw. Es zeigt, **was wo läuft**.
- Man kann z. B. nach einer Software-Version suchen. `apache 2.4.1` liefert alle Server, die diese Version in ihrem HTTP-Header angeben, aufgeteilt nach Land, Organisation und Port.
- **Warum nützlich:** Bei einem Penetration Test oder einer Schwachstellenanalyse sieht man so, welche Systeme betroffen sein könnten, besonders wenn es für diese Version eine bekannte CVE gibt.

**Weitere Suchanfragen aus dem Raum:**
| Suchanfrage | Was sie findet |
|---|---|
| `apache 2.4.1` | Server mit Apache-Version 2.4.1 |
| _✏️ weitere Query_ | |

### 🦠 VirusTotal: Dateien und Links prüfen
- Sammelt die Ergebnisse von **über 70 Antivirus-Programmen und Website-Scannern** an einem Ort.
- Man kann eine **Datei, URL, Domain oder einen Datei-Hash** prüfen und sieht, wie viele Scanner es als bösartig einstufen.
- Nicht 100 % sicher, aber im **Blue Team** (Verteidigung) sehr beliebt, um schnell eine Einschätzung zu verdächtigen Dateien und Links zu bekommen und neue Bedrohungen zu beobachten.

### 🔢 CVE: das Wörterbuch der Schwachstellen
- Jede bestätigte Schwachstelle bekommt eine eindeutige Nummer im Format **CVE-JAHR-NUMMER**, z. B. `CVE-2025-55182`.
- Besonders bekannte Schwachstellen bekommen sogar Namen, z. B. **Heartbleed**, **Log4Shell** oder **React2Shell**.
- Jede CVE erhält eine Bewertung (**CVSS-Score**), unter anderem nach:
  - **Auswirkung:** Wie viel Schaden kann sie anrichten?
  - **Komplexität:** Wie leicht ist sie auszunutzen?
  - **Wahrscheinlichkeit:** Wie wahrscheinlich ist es, dass jemand sie ausnutzt?
- Firmen beheben die Schwachstellen mit dem **höchsten Score zuerst**.
- Weil alle (Hersteller, Forschende, Tools) dieselbe Nummer verwenden, ist immer klar, über welche Lücke man spricht.
- **ExploitDB** sammelt CVEs zusammen mit **Proof of Concepts (PoCs)**, also Skripten, die zeigen, dass die Lücke wirklich ausnutzbar ist.

### 📖 Dokumentation und Man Pages
- Die **offizielle Dokumentation** eines Tools ist verlässlicher und aktueller als Tutorials von Dritten. Bei Problemen sollte sie die **erste** Anlaufstelle sein, nicht die letzte.
- Unter Linux gibt es zu fast jedem Befehl eine Anleitung direkt im Terminal, die **Man Page**:
```bash
man <befehl>    # z. B. man ls
```

### 🐙 GitHub als Informationsquelle
- Security-Forschende veröffentlichen auf GitHub oft **PoC-Code, Tools und Analysen**, häufig schneller als offizielle Stellen.
- Wenn man eine CVE-Nummer auf GitHub sucht, findet man oft passende Repos mit PoCs oder Scannern.
- ⚠️ **Vorsicht:** Nicht jeder PoC ist zuverlässig. Manche sind unvollständig, absichtlich fehlerhaft oder sogar **selbst Schadsoftware**. Immer zuerst prüfen, was man ausführt!

## 🔍 Praxisteil
_✏️ Beschreib kurz, was du im praktischen Teil mit dem GitHub-Repository gemacht hast (ohne Flags)._

## 💡 Was war schwierig / was nehme ich mit?
_✏️ Deine eigenen Gedanken hier, z. B. welches Tool du am spannendsten fandest._
