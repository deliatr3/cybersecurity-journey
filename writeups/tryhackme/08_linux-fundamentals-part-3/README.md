# Linux Fundamentals Part 3

| | |
|---|---|
| **Link** | https://tryhackme.com/room/linuxfundamentalspart3 |
| **Pfad / Modul** | Pre Security → Linux Fundamentals Part 3 |
| **Schwierigkeit** | Easy |
| **Datum** | 04.12.2026 |
| **Themen** | Texteditoren, Dateien herunterladen und übertragen, Prozesse, Services, Cronjobs, Paketverwaltung, Logs |

## 🎯 Worum geht es?
Der letzte Teil der Linux-Reihe. Nach „umschauen“ (Teil 1) und „Dateien verändern“ (Teil 2) geht es jetzt darum, ein Linux-System **wirklich zu benutzen und zu verwalten**: Dateien im Terminal bearbeiten, Dateien zwischen Rechnern verschieben, laufende Programme kontrollieren, Aufgaben automatisch planen, Software installieren und in Logs nachschauen, was passiert ist.

> 💡 **In einem Satz:** Teil 3 ist „das System im Griff haben“: was läuft, was automatisch passiert und was aufgezeichnet wird.

## 🧠 Was ich gelernt habe

### ✏️ 1. Texteditoren im Terminal
**Einfach gesagt:** Für kurze Texte reicht `echo "text" > datei`. Für alles Längere braucht man einen Editor, der direkt im Terminal läuft.

| Editor | Für wen | Wichtig |
|---|---|---|
| `nano` | Einsteiger, einfach | Die Tastenkürzel stehen unten am Rand. `^` heißt **Strg**, also `^X` = Strg + X zum Beenden |
| `vim` | Fortgeschrittene, sehr mächtig | Hat verschiedene Modi, braucht Übung. Gibt es fast auf jedem Linux-System |

```bash
nano datei.txt     # Datei mit nano öffnen (oder neu anlegen)
```

### 🌐 2. Dateien herunterladen und übertragen
| Befehl | Wofür | Beispiel |
|---|---|---|
| `wget` | Datei aus dem Internet (HTTP/HTTPS) herunterladen | `wget https://beispiel.de/datei.txt` |
| `scp` | Datei **per SSH** zwischen zwei Rechnern kopieren | `scp datei.txt benutzer@ip:/home/benutzer/` |
| `python3 -m http.server` | Den aktuellen Ordner als **kleinen Webserver** freigeben (Port 8000) | danach von einem anderen Rechner mit `wget http://ip:8000/datei` holen |

**Merkhilfen:**
- `scp` = „`cp` über SSH“. Aufbau wie `cp`: **zuerst Quelle, dann Ziel**. Es geht in beide Richtungen (von mir zum Server oder vom Server zu mir).
- Der Python-Webserver läuft so lange, bis man ihn mit **Strg + C** beendet.

🔒 **Warum ist das für Security wichtig?** Genau so bringen Pentester ihre Tools auf ein Zielsystem (Python-Webserver auf dem eigenen Rechner, `wget` auf dem Ziel). Wer verteidigt, sollte solche Downloads in den Logs erkennen.

### ⚙️ 3. Prozesse: Was läuft gerade?
**Einfach gesagt:** Jedes laufende Programm ist ein **Prozess** und bekommt eine Nummer, die **PID** (Process ID). Neue Prozesse bekommen einfach die nächste freie Nummer.

| Befehl | Was er macht |
|---|---|
| `ps` | zeigt die Prozesse meiner aktuellen Sitzung |
| `ps aux` | zeigt **alle** Prozesse von allen Benutzern |
| `top` | zeigt Prozesse **live**, aktualisiert sich laufend (Beenden mit `q`) |
| `kill <PID>` | schickt einem Prozess ein Signal, standardmäßig „bitte beenden“ |

**Signale beim Beenden:**
| Signal | Bedeutung | Vergleich |
|---|---|---|
| `SIGTERM` | Prozess beenden, er darf vorher noch **aufräumen** | höflich bitten |
| `SIGKILL` | Prozess **sofort** beenden, ohne Aufräumen | Stecker ziehen |
| `SIGSTOP` | Prozess **anhalten** (pausieren) | Pause-Taste |

**Der erste Prozess:** Beim Start des Systems startet zuerst **systemd** (PID 1). Alle anderen Programme sind „Kinder“ von systemd. Linux trennt Prozesse über **Namespaces** voneinander, damit sie sich nicht in die Quere kommen.

### 🔄 4. Services mit systemctl steuern
**Einfach gesagt:** Ein **Service** ist ein Programm, das im Hintergrund läuft, z. B. ein Webserver. Mit `systemctl` steuert man es.

```bash
systemctl start apache2     # Service jetzt starten
systemctl stop apache2      # Service jetzt stoppen
systemctl enable apache2    # Service bei jedem Systemstart automatisch starten
systemctl disable apache2   # nicht mehr automatisch starten
systemctl status apache2    # nachschauen, ob er läuft
```

**Merkhilfe:** `start`/`stop` = **jetzt**. `enable`/`disable` = **ab dem nächsten Neustart**.

### ⏯️ 5. Vordergrund und Hintergrund
| Was | Wie |
|---|---|
| Befehl direkt im Hintergrund starten | `&` ans Ende hängen, z. B. `./skript.sh &` |
| Laufenden Befehl anhalten und in den Hintergrund schicken | **Strg + Z** |
| Hintergrund-Prozess wieder nach vorne holen | `fg` |

So kann man im Terminal weiterarbeiten, während etwas Langes im Hintergrund läuft.

### ⏰ 6. Cronjobs: Aufgaben automatisch planen
**Einfach gesagt:** **Cron** ist wie ein Wecker für Befehle. Man legt fest, **wann** ein Befehl automatisch laufen soll, z. B. jeden Tag ein Backup.

Bearbeiten mit:
```bash
crontab -e
```

Jede Zeile hat **5 Zeitfelder** und danach den Befehl:

| MIN | HOUR | DOM | MON | DOW | CMD |
|---|---|---|---|---|---|
| Minute | Stunde | Tag im Monat | Monat | Wochentag | Befehl |

- `*` heißt „egal / jeder“.
- Beispiel: `0 */12 * * * cp -R /home/benutzer/Dokumente /var/backups/` = alle 12 Stunden zur vollen Stunde ein Backup.
- Mit `@reboot` läuft ein Befehl bei jedem Systemstart.
- Tipp: Die Website [crontab.guru](https://crontab.guru) übersetzt Cron-Zeilen in normale Sprache.

🔒 **Warum ist das für Security wichtig?** Angreifer verstecken gern Befehle in Cronjobs, damit ihr Zugang einen Neustart überlebt. Beim Untersuchen eines Systems lohnt sich also ein Blick in die Crontabs.

### 📦 7. Software installieren (Paketverwaltung)
**Einfach gesagt:** Unter Ubuntu/Debian installiert man Programme mit `apt`, ähnlich wie ein App Store für die Kommandozeile. Die Programme kommen aus **Repositories** (Quellen).

```bash
sudo apt update              # Liste der verfügbaren Pakete aktualisieren
sudo apt install <paket>     # Paket installieren
sudo apt remove <paket>      # Paket entfernen
```

- Weitere Quellen fügt man mit `add-apt-repository` hinzu oder legt eine Datei in `/etc/apt/sources.list.d/` ab.
- **GPG-Schlüssel** sind wie ein Echtheitssiegel: Damit prüft das System, dass ein Paket wirklich vom Hersteller kommt und nicht verändert wurde.

### 📜 8. Logs: Was ist passiert?
**Einfach gesagt:** Logs sind das **Tagebuch** des Systems. Sie liegen meistens in `/var/log`.

| Log | Was drinsteht |
|---|---|
| Webserver (z. B. `/var/log/apache2/`) | **Access Log**: wer (IP) wann welche Datei aufgerufen hat. **Error Log**: Fehler |
| Fail2ban | blockierte IP-Adressen nach zu vielen Fehlversuchen beim Login |
| UFW (Firewall) | erlaubte und blockierte Verbindungen |
| `auth.log` | Anmeldungen und `sudo`-Nutzung |

- **Log Rotation:** Alte Logs werden automatisch archiviert (z. B. `access.log.1`) oder gelöscht, damit die Festplatte nicht volläuft.

🔒 **Warum ist das für Security wichtig?** Im SOC sind Logs die wichtigste Quelle: Daran erkennt man Angriffe und kann nachvollziehen, was ein Angreifer gemacht hat.

## 🔍 Vorgehen (Praxisteil)
1. Introduction: Einführung ins Kapitel
2. Deploy Your Linux Machine: Lab Machine starten und per SSH verbinden
3. Terminal Text Editors: _✏️ Was hast du hier gemacht? (z. B. eine Datei mit nano geöffnet und den Inhalt gelesen)_
4. General/Useful Utilities: _✏️ z. B. mit wget eine Datei vom Webserver der Lab Machine heruntergeladen_
5. Processes 101: _✏️ z. B. mit ps aux einen bestimmten Prozess gesucht, Services mit systemctl gestoppt/aktiviert_
6. Maintaining Your System: Automation: _✏️ z. B. eine Crontab-Zeile gelesen und herausgefunden, wann sie läuft_
7. Maintaining Your System: Package Management: _✏️_
8. Maintaining Your System: Logs: _✏️ z. B. im Apache Access Log nachgeschaut, welche IP welche Datei aufgerufen hat_

## 💡 Was war schwierig / was nehme ich mit?
_✏️ Deine eigenen Worte: Was war neu, was war schwierig, was fandest du spannend?_
