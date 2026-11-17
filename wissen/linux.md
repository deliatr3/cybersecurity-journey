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
