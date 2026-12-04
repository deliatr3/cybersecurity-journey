# 🐧 Linux

## Kurz erklärt
_In eigenen Worten: Was ist Linux und warum ist es in der Security so wichtig?_

## Wichtige Befehle
| Befehl | Bedeutung |
|---|---|
| `whoami` | zeigt den aktuellen Benutzer |
| `echo "text"` | gibt Text aus |
| `pwd` | aktuelles Verzeichnis anzeigen |
| `ls -a` | alle Dateien inkl. versteckter (beginnen mit `.`) |
| `ls -l` | Details inkl. Berechtigungen |
| `ls -la` | beides kombiniert |
| `cd <ordner>` | Verzeichnis wechseln |
| `cat <datei>` | Datei anzeigen |
| `find -name <name>` | Datei nach Namen suchen |
| `find / -name <name> 2>/dev/null` | im ganzen System suchen, Fehlermeldungen ausblenden |
| `grep "text" <datei>` | Text in einer Datei suchen |
| `grep -r "text" .` | Text in allen Dateien im Ordner suchen |
| `touch <datei>` | leere Datei erstellen |
| `mkdir <ordner>` | Ordner erstellen |
| `cp <alt> <neu>` | Datei kopieren |
| `mv <alt> <neu>` | Datei verschieben / umbenennen |
| `rm <datei>` | Datei löschen (kein Papierkorb!) |
| `rm -R <ordner>` | Ordner samt Inhalt löschen |
| `man <befehl>` | Anleitung (Man Page) zu einem Befehl |
| `su <benutzer>` / `su -l <benutzer>` | zu anderem Benutzer wechseln |
| `chmod 755 <datei>` | Rechte setzen |
| `id` | Benutzer und Gruppen anzeigen |
| `sudo -l` | erlaubte sudo-Befehle anzeigen |
| `ssh benutzer@ip` | per SSH verschlüsselt auf einen anderen Rechner einloggen |
| `nano <datei>` | Datei im Terminal bearbeiten (Beenden: Strg + X) |
| `wget <url>` | Datei aus dem Internet herunterladen |
| `scp <quelle> benutzer@ip:<ziel>` | Datei per SSH auf einen anderen Rechner kopieren (geht auch umgekehrt) |
| `python3 -m http.server` | aktuellen Ordner als Webserver freigeben (Port 8000) |
| `sudo apt update` / `sudo apt install <paket>` | Paketliste aktualisieren / Software installieren |

## Prozesse & Services
| Befehl | Bedeutung |
|---|---|
| `ps` / `ps aux` | eigene / alle Prozesse anzeigen |
| `top` | Prozesse live anzeigen (`q` zum Beenden) |
| `kill <PID>` | Prozess beenden (Standard: SIGTERM) |
| `kill -9 <PID>` | Prozess sofort beenden (SIGKILL) |
| `systemctl start/stop <service>` | Service jetzt starten / stoppen |
| `systemctl enable/disable <service>` | Service beim Systemstart (nicht) automatisch starten |
| `systemctl status <service>` | Status eines Service anzeigen |
| `befehl &` | Befehl im Hintergrund starten |
| Strg + Z / `fg` | laufenden Befehl anhalten / wieder in den Vordergrund holen |

- **PID** = Nummer eines Prozesses. **systemd** startet als Erstes (PID 1).
- Signale: `SIGTERM` = höflich beenden, `SIGKILL` = sofort beenden, `SIGSTOP` = pausieren

## Cronjobs
- Bearbeiten mit `crontab -e`
- Aufbau: `MIN HOUR DOM MON DOW Befehl` (Minute, Stunde, Tag im Monat, Monat, Wochentag), `*` = jeder
- Beispiel: `0 */12 * * * <befehl>` = alle 12 Stunden
- `@reboot <befehl>` = bei jedem Systemstart
- Hilfe: [crontab.guru](https://crontab.guru)
- 🔒 Angreifer nutzen Cronjobs, um Zugang dauerhaft zu behalten

## Logs
| Ort | Inhalt |
|---|---|
| `/var/log/apache2/access.log` | wer (IP) welche Seite/Datei aufgerufen hat |
| `/var/log/apache2/error.log` | Fehler des Webservers |
| `/var/log/auth.log` | Anmeldungen, sudo-Nutzung |
| `/var/log/ufw.log` / Fail2ban | Firewall bzw. gesperrte IPs |

- **Log Rotation**: alte Logs werden archiviert (z. B. `access.log.1`) oder gelöscht

## Operatoren
| Operator | Bedeutung |
|---|---|
| `&` | Befehl im Hintergrund ausführen |
| `&&` | zweiten Befehl erst nach dem ersten ausführen |
| `>` | Output in Datei schreiben (überschreibt) |
| `>>` | Output an Datei anhängen |

## Wichtige Ordner
| Ordner | Inhalt |
|---|---|
| `/` | oberste Ebene (Root des Dateisystems) |
| `/etc` | Einstellungen (z. B. `passwd`, `shadow`, `sudoers`) |
| `/var` | variable Daten, Logs in `/var/log` |
| `/etc/apt/sources.list.d/` | zusätzliche Paketquellen für apt |
| `/home` | Ordner der normalen Benutzer |
| `/root` | Ordner des root-Benutzers (nicht `/home/root`) |
| `/tmp` | temporär, jeder darf schreiben, wird beim Neustart geleert |

## Dateirechte
- `r` = lesen, `w` = schreiben/ändern, `x` = ausführen
- Jede Datei hat einen **Besitzer** und eine **Gruppe** mit jeweils eigenen Rechten
- Anzeigen mit `ls -l`
- _✏️ später: chmod-Zahlen (z. B. 755)_

## Gelernt in
- [TryHackMe: Linux Fundamentals Part 1](../writeups/tryhackme/06_linux-fundamentals-part-1/)
- [TryHackMe: Linux Fundamentals Part 2](../writeups/tryhackme/07_linux-fundamentals-part-2/)
- [TryHackMe: Linux Fundamentals Part 3](../writeups/tryhackme/08_linux-fundamentals-part-3/)
