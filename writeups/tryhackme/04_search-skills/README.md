# Search Skills

| | |
|---|---|
| **Link** | [https://tryhackme.com/room/searchskills] |
| **Pfad / Modul** | Pre Security  |
| **Schwierigkeit** | Easy |
| **Datum** | 13.11.2026 |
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
| `country` | Restrict results to a specific country code |
| `port` | Filter by a specific port number or a range |
| `org` | Scope resuts in a named organisation or ASN Identifier |
| `hostname` | Match against a specific hostname or domain |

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
1. Shodan (TryScanMe): hier musste ich apache in Shodan suchen und dann anschliessend die Domain eingeben, die mit einer bestimmten IP Adresse assoziiert ist.
2. VirusTotal (TryDetectMe): hier musste ich auf TryDetectMe nach einem bestimmten .exe File suchen und anschliessend angeben, wie viele Security Vendors diese Datei bereits als gefährlich reported haben
3. Vulneravulity Databases (CVE): Ich musste in der Datenbank nach einer Schwachstelle suchen und dann den CVSS score zu dieser Schwachstelle suchen
4. Technical Documentation (MAN): Hier musste ich im MANual nach nc (netcat) suchen und anschliessend einen command suchen, der mir erlaubt, eine Verbundung zu einem Host über einen Port herzustellen
5. Bei GitHub musste ich eine fiktive CVE suchen und dann das README lesen des Repos

## 💡 Was war schwierig / was nehme ich mit?
VirusTotal, CVE und Github kannte ich bereits. Fun fact: Meine Bachelor Thesis hat mit CVE's zu tun.
Shodan und Manpages kannte ich noch nicht.
Schwierig war es nicht wirklich
