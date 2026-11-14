# 🐧 Linux

## Kurz erklärt
_In eigenen Worten: Was ist Linux und warum ist es in der Security so wichtig?_

## Wichtige Befehle
| Befehl | Bedeutung |
|---|---|
| `whoami` | zeigt den aktuellen Benutzer |
| `echo "text"` | gibt Text aus |
| `pwd` | aktuelles Verzeichnis anzeigen |
| `ls -la` | alle Dateien inkl. versteckter, mit Rechten |
| `cd <ordner>` | Verzeichnis wechseln |
| `cat <datei>` | Datei anzeigen |
| `find -name <name>` | Datei nach Namen suchen |
| `find / -name <name> 2>/dev/null` | im ganzen System suchen, Fehlermeldungen ausblenden |
| `grep "text" <datei>` | Text in einer Datei suchen |
| `grep -r "text" .` | Text in allen Dateien im Ordner suchen |
| `chmod 755 <datei>` | Rechte setzen |
| `id` | Benutzer und Gruppen anzeigen |
| `sudo -l` | erlaubte sudo-Befehle anzeigen |
| `ssh user@host` | per SSH verbinden |

## Operatoren
| Operator | Bedeutung |
|---|---|
| `&` | Befehl im Hintergrund ausführen |
| `&&` | zweiten Befehl erst nach dem ersten ausführen |
| `>` | Output in Datei schreiben (überschreibt) |
| `>>` | Output an Datei anhängen |

## Dateirechte
_rwx, Besitzer/Gruppe/Andere, chmod-Zahlen …_

## Gelernt in
- [TryHackMe: Linux Fundamentals Part 1](../writeups/tryhackme/06_linux-fundamentals-part-1/)
