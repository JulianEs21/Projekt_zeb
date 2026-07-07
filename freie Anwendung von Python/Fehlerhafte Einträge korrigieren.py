#!/usr/bin/env python3
import csv
import sys


def format_name(name: str) -> str:
    """Korrigiert Groß-/Kleinschreibung."""
    if not name:
        return ""
    return name.strip().capitalize()


def main():
    if len(sys.argv) != 3:
        print("Nutzung: csv_auto_wohnort.py <eingabe.csv> <ausgabe.csv>")
        sys.exit(1)

    eingabe_datei = sys.argv[1]
    ausgabe_datei = sys.argv[2]

    try:
        wohnort_lookup = {}
        with open(eingabe_datei, newline='', encoding='utf-8') as infile:
            reader = csv.DictReader(infile, skipinitialspace=True)
            if reader.fieldnames is not None:
                reader.fieldnames = [
                    name.strip() if name else name
                    for name in reader.fieldnames
                ]
            for row in reader:
                name = format_name((row.get("Name", "") or "").strip())
                vorname = format_name((row.get("Vorname", "") or "").strip())
                wohnort = (row.get("Wohnort", "") or "").strip()
                if wohnort:
                    wohnort_lookup[(name.lower(), vorname.lower())] = wohnort

        with open(
            eingabe_datei, newline='', encoding='utf-8'
        ) as infile, open(
            ausgabe_datei, mode='w', newline='', encoding='utf-8'
        ) as outfile:
            reader = csv.DictReader(infile, skipinitialspace=True)
            if reader.fieldnames is not None:
                reader.fieldnames = [
                    name.strip() if name else name
                    for name in reader.fieldnames
                ]
            fieldnames = ["Name", "Vorname", "Wohnort"]
            writer = csv.DictWriter(outfile, fieldnames=fieldnames)
            writer.writeheader()

            for row in reader:
                name = format_name((row.get("Name", "") or "").strip())
                vorname = format_name((row.get("Vorname", "") or "").strip())
                wohnort = (row.get("Wohnort", "") or "").strip()

                if not wohnort:
                    wohnort = wohnort_lookup.get(
                        (name.lower(), vorname.lower()), ""
                    )

                writer.writerow({
                    "Name": name,
                    "Vorname": vorname,
                    "Wohnort": wohnort
                })

        print(f"  Korrigierte CSV gespeichert unter: {ausgabe_datei}")

    except FileNotFoundError:
        print(f"Datei nicht gefunden: {eingabe_datei}")
    except Exception as e:
        print(f"  Fehler: {e}")


if __name__ == "__main__":
    main()
