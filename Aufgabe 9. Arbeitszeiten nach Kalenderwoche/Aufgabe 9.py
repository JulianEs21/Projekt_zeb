#!/usr/bin/env python3
"""

Arbeitszeiteinträge nach ISO-Kalendeerwoche zusammenfassen.
- Liest CSV mit Spalten: Datum (YYYY-MM-DD), Stunden
- Summiert Stunden pro Kalenderwoche
- Markiert Wochen unter 35 Stunden
- Behandelt ungültige Datumswerte
"""


import csv
import sys
from pathlib import Path
from collections import defaultdict
from datetime import datetime


def lade_arbeitszeiten(dateipfad: Path):
    """Lädt Arbeitszeiteinträge aus CSV und prüft Datum und Stunden."""
    einträge = []
    try:
        with open(dateipfad, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for zeile in reader:
                datum_str = zeile.get("Datum", "").strip()
                stunden_str = zeile.get("Stunden", "").strip()

                # Datum prüfen
                try:
                    datum = datetime.strptime(datum_str, "%Y-%m-%d").date()
                except ValueError:
                    print(f"   Ungültiges Datum übersprungen: {datum_str}")
                    continue

                # Stunden prüfen
                try:
                    stunden = float(stunden_str)
                    if stunden < 0:
                        msg = "   Ungültiger Stundenwert übersprungen:"
                        print(f"{msg} {stunden_str}")
                        continue
                except ValueError:
                    msg = "   Ungültiger Stundenwert übersprungen:"
                    print(f"{msg} {stunden_str}")
                    continue

                einträge.append({"Datum": datum, "Stunden": stunden})
    except FileNotFoundError:
        print(f"Datei nicht gefunden: {dateipfad}")
        sys.exit(1)
    return einträge


def summiere_nach_kw(einträge):
    """Summiert Stunden po ISO-Kalenderwoche."""
    summen = defaultdict(float)
    for eintrag in einträge:
        jahr, kw, _ = eintrag["Datum"].isocalendar()
        summen[(jahr, kw)] += eintrag["Stunden"]
    return summen


def speichere_csv(summen, ausgabedatei: Path):
    """Speichert die Wochenstunden als CSV."""
    try:
        with open(
            ausgabedatei, mode="w", newline='', encoding='utf-8'
        ) as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(
                ["Jahr", "Kalenderwoche", "Gesamtstunden", "Status"]
            )
            for (jahr, kw), stunden in sorted(summen.items()):
                status = "OK" if stunden >= 35 else "UNTER 35h"
                writer.writerow([jahr, kw, f"{stunden:.2f}", status])
        print(f"  Ergebnisse gespeichert in: {ausgabedatei}")
    except Exception as e:
        print(f"Fehler beim Speichern: {e}")


def main():
    if len(sys.argv) != 3:
        print(
            "Nutzung: python arbeitszeit_auswertung.py "
            "<eingabe.csv> <ausgabe.csv>"
        )
        sys.exit(1)

    eingabe = Path(sys.argv[1])
    ausgabe = Path(sys.argv[2])

    einträge = lade_arbeitszeiten(eingabe)
    summen = summiere_nach_kw(einträge)
    speichere_csv(summen, ausgabe)


if __name__ == "__main__":
    main()
