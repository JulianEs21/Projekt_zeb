#!/usr/bin/env python3
"""
Kosten prüfen, zusammenfassen und als CSV-Datei ausgeben.
Eingabe: CSV-Datei mit den Spalten: Datum, Kategorie, Betrag
Ausgabe: CSV-Datei mit geprüften Einträgen, Summen und Grenzwert-Markierung
"""

import csv
import sys
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Optional

STANDARD_GRENZWERT = 100.0


def lade_kosten(dateipfad: Path) -> List[Dict[str, object]]:
    """Lädt Kosten aus einer CSV-Datei und prüft die Werte."""
    kosten = []
    try:
        with open(dateipfad, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for zeile in reader:
                eintrag = validiere_zeile(zeile, reader.line_num)
                if eintrag is not None:
                    kosten.append(eintrag)
    except FileNotFoundError:
        print(f"Datei nicht gefunden: {dateipfad}")
        sys.exit(1)
    return kosten


def validiere_zeile(
    zeile: Dict[str, str], line_num: int
) -> Optional[Dict[str, object]]:
    """Validiert einen CSV-Eintrag und lehnt ungültige oder
    negative Beträge ab."""
    roher_betrag = zeile.get('Betrag', '')
    try:
        betrag = float(roher_betrag)
    except (ValueError, TypeError):
        print(
            f"Fehler: Ungültiger Betrag '{roher_betrag}' in Zeile {line_num}"
        )
        return None

    if betrag < 0:
        print(
            (
                f"Warnung: Negativer Betrag gefunden ({betrag}) "
                f"in Zeile {line_num} - übersprungen."
            )
        )
        return None

    return {
        'Datum': zeile.get('Datum', ''),
        'Kategorie': zeile.get('Kategorie', ''),
        'Betrag': betrag
    }


def berechne_gesamtsumme(kosten: List[Dict[str, object]]) -> float:
    """Berechnet die Gesamtsumme aller validen Kosten."""
    return sum(eintrag['Betrag'] for eintrag in kosten)


def summiere_kosten_pro_kategorie(
    kosten: List[Dict[str, object]]
) -> Dict[str, float]:
    """Summiert Kosten pro Kategorie."""
    summen = defaultdict(float)
    for eintrag in kosten:
        summen[eintrag['Kategorie']] += eintrag['Betrag']
    return dict(summen)


def finde_teuerste_position(
    kosten: List[Dict[str, object]]
) -> Optional[Dict[str, object]]:
    """Bestimmt die teuerste Einzelposition."""
    if not kosten:
        return None
    return max(kosten, key=lambda eintrag: eintrag['Betrag'])


def kennzeichne_grosse_positionen(
    kosten: List[Dict[str, object]], grenzwert: float
) -> List[Dict[str, object]]:
    """Kennzeichnet Positionen, die den Grenzwert überschreiten."""
    gekennzeichnet = []
    for eintrag in kosten:
        gekennzeichnet.append({
            **eintrag,
            'UeberGrenzwert': eintrag['Betrag'] > grenzwert
        })
    return gekennzeichnet


def speichere_bericht(
    kosten: List[Dict[str, object]],
    gesamt: float,
    kategorien: Dict[str, float],
    teuerste: Optional[Dict[str, object]],
    ausgabedatei: Path,
    grenzwert: float
) -> None:
    """Speichert die Auswertung als CSV-Datei."""
    try:
        with open(ausgabedatei, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            ueberschrift = f'Ueber {grenzwert:.2f}'
            writer.writerow(['Datum', 'Kategorie', 'Betrag', ueberschrift])
            for eintrag in kosten:
                writer.writerow([
                    eintrag['Datum'],
                    eintrag['Kategorie'],
                    f"{eintrag['Betrag']:.2f}",
                    'ja' if eintrag['UeberGrenzwert'] else 'nein'
                ])

            writer.writerow([])
            writer.writerow(['Gesamtsumme', f'{gesamt:.2f}'])
            writer.writerow([])
            writer.writerow(['Kategorie', 'Summe (€)'])
            for kategorie, betrag in kategorien.items():
                writer.writerow([kategorie, f'{betrag:.2f}'])

            if teuerste is not None:
                writer.writerow([])
                writer.writerow([
                    'Teuerste Einzelposition',
                    'Datum',
                    'Kategorie',
                    'Betrag'
                ])
                writer.writerow([
                    '',
                    teuerste['Datum'],
                    teuerste['Kategorie'],
                    f"{teuerste['Betrag']:.2f}"
                ])

        print(f"Ergebnisse gespeichert in: {ausgabedatei}")
    except Exception as e:
        print(f"Fehler beim Speichern: {e}")
        sys.exit(1)


def drucke_zusammenfassung(
    gesamt: float,
    kategorien: Dict[str, float],
    teuerste: Optional[Dict[str, object]],
    grenzwert: float
) -> None:
    """Gibt die wichtigsten Auswertungswerte auf der Konsole aus."""
    print(f"Gesamtsumme: {gesamt:.2f} €")
    print('Summe je Kategorie:')
    for kategorie, betrag in kategorien.items():
        print(f"  {kategorie}: {betrag:.2f} €")
    if teuerste is not None:
        print(
            f"Teuerste Einzelposition: {teuerste['Kategorie']} "
            f"am {teuerste['Datum']} für {teuerste['Betrag']:.2f} €"
        )
    print(f"Grenzwert: {grenzwert:.2f} €")


def main() -> None:
    if len(sys.argv) not in (3, 4):
        print(
            'Nutzung: python kosten_auswertung.py '
            '<eingabe.csv> <ausgabe.csv> [grenzwert]'
        )
        sys.exit(1)

    eingabe = Path(sys.argv[1])
    ausgabe = Path(sys.argv[2])
    if len(sys.argv) == 4:
        grenzwert = float(sys.argv[3])
    else:
        grenzwert = STANDARD_GRENZWERT

    kosten = lade_kosten(eingabe)
    kosten_kennzeichnung = kennzeichne_grosse_positionen(kosten, grenzwert)
    gesamt = berechne_gesamtsumme(kosten)
    kategorien = summiere_kosten_pro_kategorie(kosten)
    teuerste = finde_teuerste_position(kosten)

    drucke_zusammenfassung(gesamt, kategorien, teuerste, grenzwert)
    speichere_bericht(
        kosten_kennzeichnung,
        gesamt,
        kategorien,
        teuerste,
        ausgabe,
        grenzwert,
    )


if __name__ == '__main__':
    main()
