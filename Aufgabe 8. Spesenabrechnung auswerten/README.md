# Aufgabe 8 – Spesenabrechnung auswerten

Das Skript liest Spesen aus einer CSV-Datei ein, prüft die Einträge und erstellt einen Auswertungbericht als CSV-Datei.

- liest eine CSV-Datei mit den Spalten `Datum`, `Kategorie` und `Betrag`
- validiert die Einträge
- ignoriert ungültige oder negative Beträge
- berechnet die Gesamtsumme
- summiert die Kosten pro Kategorie
- ermittelt die teuerste Einzelposition
- markiert Positionen, die einen Grenzwert überschreiten
- speichert die Ergebnisse als CSV-Datei

Die Eingabedatei sollte ungefähr so aussehen:

```csv
Datum,Kategorie,Betrag
2026-07-01,Reise,42.50
2026-07-02,Hotel,120.00
2026-07-03,Verpflegung,18.20
```

Im Projektordner ausführen:

```powershell
python "Aufgabe 8. Spesenabrechnung auswerten\Aufgabe 8.py" "Aufgabe 8. Spesenabrechnung auswerten\Reisekosten.csv" "Aufgabe 8. Spesenabrechnung auswerten\Prüfung der Liste mit Reisekosten zu Aufgabe 8. Spesenabrechnung auswerten.csv"
```

Die erzeugte CSV enthält:
- Datum
- Kategorie
- Betrag
- Kennzeichnung, ob der Grenzwert überschritten wurde

Zusätzlich werden im Terminal:
- Gesamtsumme
- Summe je Kategorie
- teuerste Einzelposition
- Grenzwert angezeigt
