# Aufgabe 9 – Arbeitszeiten nach Kalenderwoche

Das Skript wertet Arbeitszeiteinträge aus einer CSV-Datei aus und fasst sie nach ISO-Kalenderwoche zusammen.

- liest eine CSV-Datei mit den Spalten `Datum` und `Stunden`
- summiert die Stunden pro Kalenderwoche
- markiert Wochen mit weniger als 35 Stunden
- schreibt die Ergebnisse als neue CSV-Datei
- überspringt ungültige Datums- oder Stundenwerte

Die Eingabedatei sollte so aussehen:

```csv
Datum,Stunden
2026-07-01,8
2026-07-02,6
2026-07-03,7.5
```

Im Projektordner ausführen:

```powershell
python "Aufgabe 9. Arbeitszeiten nach Kalenderwoche\Aufgabe 9.py" "Aufgabe 9. Arbeitszeiten nach Kalenderwoche\Arbeitszeiten.csv" "Aufgabe 9. Arbeitszeiten nach Kalenderwoche\wochenbericht_neu.csv"
```

Die erzeugte CSV enthält diese Spalten:
- `Jahr`
- `Kalenderwoche`
- `Gesamtstunden`
- `Status`

Beispiel:

```csv
Jahr,Kalenderwoche,Gesamtstunden,Status
2026,27,35.50,OK
2026,28,30.00,UNTER 35h
```
