Projekt_zeb — Kurz-README

Kurzbeschreibung
- **Projekt**: Sammlung von Übungsaufgaben zur Datenanalyse mit Python.

Voraussetzungen
- **Python**: Version 3.8 oder neuer
- **Virtuelle Umgebung**: Es ist empfohlen, eine `.venv`-Umgebung zu verwenden.
Eine virtuelle Umgebung trennt projektbezogene Python-Pakete von systemweiten Installationen, erhöht Reproduzierbarkeit und verhindert Versionskonflikte zwischen Projekten.


1. Virtuelle Umgebung aktivieren (PowerShell):

```
.\.venv\Scripts\Activate.ps1
```

oder (cmd / Git Bash):

```
.\.venv\Scripts\activate
```

2. Abhängigkeiten installieren:

```
pip install -r requirements.txt
```

Wenn keine `requirements.txt` vorhanden ist, kann man die wichtigsten Pakete direkt installieren:

```
pip install pandas numpy streamlit
```

Skripte ausführen
- **Aufgabe 12**: `python "Aufgabe 12. Datenqualitätsbericht/Aufgabe 12.py"`
- **Aufgabe 11**: `python "Aufgabe 11. Umfrageergebnisse mit Pandas/Aufgabe 11.py"`
- **Aufgabe 10**: `python "Aufgabe 10. Server-Logdatei analysieren/Aufgabe 10.py"`

- **Pfad**: Skripte am besten aus dem Projektstamm mit relativen Pfaden ausführen.
- **Requirements erzeugen**: `pip freeze > requirements.txt` wenn alle benötigten Pakete installiert sind.

