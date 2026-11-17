# Linux Fundamentals Part 2

| | |
|---|---|
| **Link** | https://tryhackme.com/room/linuxfundamentalspart2 |
| **Pfad / Modul** | Pre Security → Linux Fundamentals Part 2 |
| **Schwierigkeit** | Medium |
| **Datum** | 17.11.2026 |
| **Themen** | SSH, Argumente, Man Pages, Dateien verwalten, Linux-Ordner, Berechtigungen |

## 🎯 Worum geht es?
Aufbauend auf Teil 1: Wie man sich per SSH mit einem anderen Linux-Rechner verbindet, wie man Befehle mit Zusatzoptionen erweitert, Dateien erstellt, kopiert, verschiebt und löscht, welche wichtigen Ordner es gibt und wer auf welche Dateien zugreifen darf.

> 💡 **In einem Satz:** Teil 1 war „sich umschauen“, Teil 2 ist „Dinge verändern, und wissen, ob man das überhaupt darf“.

## 🧠 Was ich gelernt habe

### 🔐 1. SSH: Von weitem auf einen Computer zugreifen
**Einfach gesagt:** SSH ist wie ein **verschlüsselter Tunnel** zwischen meinem Computer und einem anderen Computer (meist einem Linux-Server).

- Ich schreibe „Hello World“. Unterwegs im Internet sieht es für alle anderen aus wie Zeichensalat (z. B. `f6b97e4f4aca8a5`). Erst beim Ziel wird es wieder zu „Hello World“.
- Viele Linux-Server haben **keinen Desktop**, darum steuert man sie per SSH über die Kommandozeile.
- Um sich einzuloggen, braucht man nur zwei Dinge:
  1. die **IP-Adresse** des anderen Computers
  2. **Benutzername und Passwort** eines Kontos auf diesem Computer

```bash
ssh benutzername@ip-adresse
```

### 🎛️ 2. Argumente: Befehle mit Extra-Optionen
**Einfach gesagt:** Ein Befehl macht standardmäßig nur seine Grundaufgabe. Mit einem **Argument** (auch Flag oder Switch genannt) sagt man ihm, dass er etwas mehr oder anders machen soll. Argumente schreibt man mit einem **Bindestrich**.

| Ohne Argument | Mit Argument |
|---|---|
| `ls` zeigt Dateien, aber **keine versteckten** | `ls -a` zeigt **alle** Dateien, auch versteckte |
| `ls` zeigt nur die Namen | `ls -l` zeigt **Details** (z. B. Berechtigungen) |

**Woher weiß ich, welche Argumente es gibt?** Mit der **Man Page** („Bedienungsanleitung“) des Befehls:
```bash
man ls      # zeigt die Anleitung zu ls
```

### 📁 3. Dateien und Ordner verwalten
| Befehl | Steht für | Was er macht | Beispiel |
|---|---|---|---|
| `touch` | touch | erstellt eine **leere Datei** | `touch recipe` |
| `mkdir` | make directory | erstellt einen **Ordner** | `mkdir mydirectory` |
| `cp` | copy | **kopiert** eine Datei (Original bleibt) | `cp recipe recipe2` |
| `mv` | move | **verschiebt oder benennt um** (Original wandert mit) | `mv recipe recipe2` |
| `rm` | remove | **löscht** eine Datei | `rm recipe` |
| `rm -R` | remove (rekursiv) | **löscht einen Ordner** samt Inhalt | `rm -R mydirectory` |

**Merkhilfen:**
- `touch` macht nur eine **leere** Datei. Inhalt kommt z. B. mit `echo "text" > datei` rein.
- **`cp` vs. `mv`:** `cp` = Fotokopie, danach gibt es zwei Dateien. `mv` = umziehen, danach gibt es nur noch eine Datei, nur an einem anderen Ort oder mit anderem Namen.
- Man muss nicht jeden Ordner einzeln mit `cd` öffnen, man kann auch den **ganzen Pfad** angeben, z. B. `cat ordner1/ordner2/notiz`.
- ⚠️ `rm` fragt nicht nach und es gibt **keinen Papierkorb**. Was weg ist, ist weg.

### 🌳 4. Die wichtigsten Linux-Ordner
**Einfach gesagt:** Das Linux-Dateisystem ist wie ein **Baum**:
- Der **Stamm** ist `/` (das „Root“, also die oberste Ebene)
- Die **Äste** sind Ordner wie `/etc`, `/var`, `/home`
- Die **Blätter** sind die Ordner und Dateien darin

| Ordner | Wofür | Merksatz |
|---|---|---|
| `/` | oberste Ebene, alles liegt darunter | der Stamm |
| `/etc` | **Einstellungen** des Systems und von Programmen, z. B. `passwd`, `shadow`, `sudoers` (wer `sudo` benutzen darf) | „Einstellungen“ |
| `/var` | Daten, die sich oft ändern, z. B. **Logs** in `/var/log` und Datenbanken | „variable Daten“ |
| `/home` | die persönlichen Ordner der normalen Benutzer | „Zuhause“ |
| `/root` | der persönliche Ordner des **root-Benutzers** (Admin). Achtung: **nicht** `/home/root`! | Admin-Zuhause |
| `/tmp` | **temporäre** Dateien, werden beim Neustart gelöscht. **Jeder** Benutzer darf hier schreiben, darum legen Pentester hier gern ihre Skripte ab | „Zwischenablage“ |

🔒 **Warum ist das für Security wichtig?** In `/etc` liegen sensible Dateien (z. B. wer Admin-Rechte hat), in `/var/log` sieht man, was auf dem System passiert ist.

### 🔑 5. Berechtigungen: Wer darf was?
**Einfach gesagt:** Nicht jeder darf alles. Für jede Datei ist festgelegt, **wer** sie **wie** benutzen darf.

Mit `ls -l` sieht man die Berechtigungen. Für den Anfang reichen die ersten drei Spalten.

**Die drei Rechte:**
| Recht | Buchstabe | Bedeutung |
|---|---|---|
| Read | `r` | Datei **öffnen/lesen** |
| Write | `w` | Datei **verändern** |
| Execute | `x` | Datei **ausführen** (z. B. ein Skript oder Programm) |

**Benutzer und Gruppen:**
- Jede Datei hat **einen Besitzer** (Owner).
- Zusätzlich kann eine **Gruppe** eigene Rechte bekommen, z. B. darf die Gruppe nur lesen, während der Besitzer alles darf.
- **Beispiel Schule:** Die IT braucht volle Rechte, um Software zu installieren. Die Schüler bekommen nur eingeschränkte Konten, damit sie nicht an die Noten oder Dateien der anderen kommen. Die IT wechselt nur dann in ein Admin-Konto, wenn es wirklich nötig ist.

**Benutzer wechseln mit `su` (switch user):**
- Man braucht den **Benutzernamen** und das **Passwort** des anderen Benutzers.
- Der **root**-Benutzer braucht kein Passwort.
- Mit `su -l` fühlt es sich so an, als hätte man sich wirklich als dieser Benutzer eingeloggt (man übernimmt mehr von seinen Einstellungen).

```bash
su benutzername       # zu einem anderen Benutzer wechseln
su -l benutzername    # wie ein „echter“ Login als dieser Benutzer
```

## 🔍 Vorgehen (Praxisteil)
1. Introduction: Einführung ins Kapitel
2. Start Your Machines: Lab Machine starten
3. Accessing Linux Remotely: eine SSH Verbindung mir der Remote Linux Maschine herstellen
4. Extending Commands: Arguments: In der Aufgabe musste ich mittels ls -a die versteckten Ordner ausgeben und dann mittels ls -lh sehen, dass der Output dieses Arguments viel detaillierter ist
5. Managing Files on Linux: Hier musste ich Fragen zum Kopieren von Files beantworten
6. Common Directories: hier musste ich Fragen zu Directory Paths beantworten
7. Permissions: Users & Group: In der letzten Aufgabe musste ich su -1 und mich in einen anderen User anmelden. Danach musste ich als User2 auf eine Datei zugreifen auf der wir noch keinen Zugriff hatten und den Inhalt dieses Files auslesen

## 💡 Was war schwierig / was nehme ich mit?
Ich bin mir bis anhin nicht gewöhnt, mit Linux zu arbeiten und ich brauchte einen Moment um zu verstehen, welche Commands für was sind. Aber ich denke desto mehr ich mit diesen Commands arbeite umso geübter bin ich dann. Ausserdem habe ich das Gefühl, es gibt viele verschiedene Wege auf Linux um eine bestimmte Sache zu tun.
