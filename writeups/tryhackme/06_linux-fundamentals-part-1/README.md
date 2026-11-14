# Linux Fundamentals Part 1

| | |
|---|---|
| **Link** | _✏️ Link zum Raum einfügen_ |
| **Pfad / Modul** | Pre Security → _✏️ Modul_ |
| **Schwierigkeit** | _✏️ Easy / Medium / Hard_ |
| **Datum** | 14.11.2026 |
| **Themen** | Linux, Terminal, Navigation, Suchen, Operatoren |

## 🎯 Worum geht es?
Erste Schritte im Linux-Terminal: Wo Linux überall eingesetzt wird, wie man Befehle ausführt, sich ohne Maus durch Ordner bewegt, Dateien durchsucht und Befehle miteinander kombiniert.

## 🧠 Was ich gelernt habe

### 🌍 Wo wird Linux eingesetzt?
Linux wirkt am Anfang einschüchternder als Windows, ist aber deutlich **leichtgewichtiger** und steckt in vielen Dingen, die man täglich benutzt:
- Webseiten bzw. die Server dahinter
- Infotainment- und Steuerungssysteme in Autos
- Kassensysteme (Point of Sale) in Geschäften
- Kritische Infrastruktur wie Ampelsteuerungen oder Industriesensoren
- Handys und andere kleine Geräte

### 💻 Das Terminal: Wer bin ich auf dieser Maschine?
- In der Cyber Security arbeitet man vor allem im **Terminal** (Kommandozeile), nicht mit der Maus, ob man Hacking-Tools ausführt oder Angreifer aufspürt.
- Ein **Befehl** ist eine Anweisung an den Computer. Was zurückkommt, nennt man **Output**. Das funktioniert wie ein Gespräch.

| Befehl | Was er macht |
|---|---|
| `whoami` | zeigt, als welcher Benutzer ich angemeldet bin. Wichtig, weil der Benutzer bestimmt, was ich auf dem System darf und was nicht |
| `echo` | gibt einen Text aus, z. B. `echo TryHackMe`. Bei mehreren Wörtern Anführungszeichen verwenden: `echo "hello world"` |

### 📂 Navigation ohne Maus
Vier Befehle reichen für fast alles:

| Befehl | Was er macht |
|---|---|
| `ls` | zeigt, was im aktuellen Ordner liegt |
| `cd` | wechselt in einen Ordner (change directory) |
| `cat` | zeigt den Inhalt einer Datei |
| `pwd` | zeigt, wo ich gerade bin (print working directory) |

💡 Dateien und Ordner werden in unterschiedlichen Farben angezeigt, auf diesem System sind **Ordner blau**.

### 🔎 Suchen statt von Hand scrollen
| Befehl | Was er macht | Beispiel |
|---|---|---|
| `find` | sucht Dateien **nach ihrem Namen** | `find -name passwords.txt` |
| `grep` | sucht **in** Dateien nach Text | `grep "password123" passwords.txt` |

Besonders praktisch bei großen Dateien wie Log-Dateien mit Hunderten von Zeilen.

### 🔗 Befehle kombinieren und Output umleiten (Operatoren)
| Operator | Was er macht |
|---|---|
| `&` | führt einen Befehl **im Hintergrund** aus, man muss nicht warten, bis er fertig ist |
| `&&` | führt zwei Befehle **nacheinander** aus, der zweite startet erst, wenn der erste fertig ist (wie Dominosteine) |
| `>` | leitet den Output **in eine Datei** um und **überschreibt** deren Inhalt |
| `>>` | wie `>`, hängt den Output aber **unten an** die Datei an, statt zu überschreiben |

Beispiel:
```bash
echo hey > welcome    # erstellt die Datei "welcome" mit dem Inhalt "hey"
cat welcome           # prüft, ob es funktioniert hat
```

## 🔍 Vorgehen (Praxisteil)
_✏️ Beschreib kurz, wie du im Praxisteil vorgegangen bist, z. B. wie du in der Log-Datei `access.log` mit `grep` gesucht hast (ohne den Flag zu verraten)._

## 💡 Was war schwierig / was nehme ich mit?
_✏️ Deine eigenen Gedanken hier._
