# Aufgabe 10 – Server-Logdatei analysieren

Dieses Skript analysiert eine Server-Logdatei, extrahiert wichtige Informationen und schreibt die Ergebnisse als CSV-Datei.

- liest eine Logdatei zeilenweise ein
- zerlegt jede Zeile in Zeitstempel, Log-Level, Meldung und Millisekunden
- zählt Einträge je Log-Level
- findet Fehler-Einträge
- erkennt langsame Anfragen anhand eines Schwellenwerts
- ermittelt die Stunden mit den meisten Fehlern
- speichert die Detailzeilen und eine Zusammenfassung als CSV

Die Eingabedatei sollte Zeilen im folgenden Format enthalten:

```text
2026-07-01 08:00:00,INFO,Server gestartet,10ms
2026-07-01 08:01:00,ERROR,Datenbankverbindung fehlgeschlagen,500ms
```

Im Projektordner ausführen:

```powershell
python "Aufgabe 10. Server-Logdatei analysieren\Aufgabe 10.py" "Aufgabe 10. Server-Logdatei analysieren\logdatei.txt" "Aufgabe 10. Server-Logdatei analysieren\auswertung.csv"
```

Optional kann ein Schwellenwert für langsame Anfragen übergeben werden:

```powershell
python "Aufgabe 10. Server-Logdatei analysieren\Aufgabe 10.py" "Aufgabe 10. Server-Logdatei analysieren\logdatei.txt" "Aufgabe 10. Server-Logdatei analysieren\auswertung.csv" 300
```

Die erzeugte CSV enthält:
- `Log-Level`
- `Zeitstempel`
- `Meldung`
- `Millisekunden`
- `Error`
- `Langsam`

Darunter folgt eine Zusammenfassung mit:
- Einträgen je Log-Level
- Error-Level-Meldungen
- langsamen Anfragen
- Stunden mit den meisten Fehlern
