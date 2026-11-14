# Linux Fundamentals Part 1

| | |
|---|---|
| **Link** | https://tryhackme.com/room/linuxfundamentalspart1 |
| **Pfad / Modul** | Pre Security → Linux Fundamentals Part 1 |
| **Schwierigkeit** | Easy |
| **Datum** | 13.11.2026 |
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
1. Introduction: in diesem Arbeitsschritt habe ich eine Intro zu Linux bekommen, musste noch nichts aktiv selbst machen
2. Talking to Linux: Hier habe ich die `whoami` command im System eingegeben und dann den Command `echo` benutzt, um TryHackMe auszugeben
3. Finding Your Way Around: Mit `ls` konnte ich einsehen, was in meinem home folder vorhanden ist. `cd` habe ich benutzt um die folders zu wechseln und dann konnte ich mit `ls` wieder schauen was in den jeweiligen Ordner war. Mit `cat` habe ich den Content der Files ausgeben
4. Let the Machine Do the Searching: mit `cd` wieder zurück zum home folder. mit `grep` und  " " habe ich den Inhalt von einem Logfile ausgegeben 
5. Shell Operators (Combining Commands):  Hier habe ich alle commands kombiniert 

## 💡 Was war schwierig / was nehme ich mit?
Ich habe bis jetzt Linux nur kurz im Studium mal angeschnitten, also ich nehme sicher alles mit was ich hier gelernt habe. Vor allem die Commands, die oftmals vergessen gehen, wenn man sie nicht regelmässig braucht.
