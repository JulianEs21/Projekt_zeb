#!/usr/bin/env python3
"""
Prozessanalyse-Skript mit Grenzwertpüfung
Berechnet Bearbeitungszeiten, Durchlaufzeiten, Wartezeiten und Statistiken
Markiert Vorgänge welche in ihrer Durchlaufzeit einen Grenzwert überschreiten
"""

import datetime as dt
from collections import defaultdict
import csv
# Beispiel Daten: (Vorgang, Schritt, Startzeit, Endzeit)
daten = [
    ("V1", "Schritt 1", "2026-07-03 08:00:00", "2026-07-03 08:30:00"),
    ("V1", "Schritt 2", "2026-07-03 08:45:00", "2026-07-03 09:15:00"),
    ("V1", "Schritt 3", "2026-07-03 09:20:00", "2026-07-03 09:50:00"),
    ("V2", "Schritt 1", "2026-07-03 08:10:00", "2026-07-03 08:40:00"),
    ("V2", "Schritt 2", "2026-07-03 08:50:00", "2026-07-03 09:30:00"),
    ("V3", "Schritt 1", "2026-07-03 07:50:00", "2026-07-03 08:40:00"),
    ("V3", "Schritt 2", "2026-07-03 09:00:00", "2026-07-03 10:30:00"),
]

# Grenzwert in Minuten
DURCHLAUF_GRENZE = 90


def parse_time(t_str):
    """Hilfsfunktion: String -> datetime"""
    return dt.datetime.strptime(t_str, "%Y-%m-%d %H:%M:%S")


def analyse_prozesse(daten):
    bearbeitungszeiten = []
    wartezeiten = []
    durchlaufzeiten = {}
    schritt_statistik = defaultdict(list)
    vorgaenge = defaultdict(list)
    vorgang_schritte = {}

    # Daten nach Vorgang gruppieren
    for vorgang, schritt, start, ende in daten:
        start_dt, ende_dt = parse_time(start), parse_time(ende)
        vorgaenge[vorgang].append((schritt, start_dt, ende_dt))

    for vorgang, schritte in vorgaenge.items():
        schritte.sort(key=lambda x: x[1])
        gesamt_start = schritte[0][1]
        gesamt_ende = schritte[-1][2]
        gesamt_dauer = (gesamt_ende - gesamt_start).total_seconds() / 60
        durchlaufzeiten[vorgang] = gesamt_dauer
        # Speichern für spätere Ausgabe
        vorgang_schritte[vorgang] = [(s, st, en) for s, st, en in schritte]

        for i, (schritt, start, ende) in enumerate(schritte):
            dauer = (ende - start).total_seconds() / 60
            bearbeitungszeiten.append((vorgang, schritt, dauer))
            schritt_statistik[schritt].append(dauer)

            if i < len(schritte) - 1:
                next_start = schritte[i+1][1]
                warte = (next_start - ende).total_seconds() / 60
                wartezeiten.append((vorgang, schritt, warte))

    schritt_avg_max = {
        schritt: {
            "avg": sum(zeiten) / len(zeiten),
            "max": max(zeiten)
        }
        for schritt, zeiten in schritt_statistik.items()
    }

    langsamster_schritt = max(
        schritt_avg_max.items(),
        key=lambda x: x[1]["avg"]
    )

    return {
        "bearbeitungszeiten": bearbeitungszeiten,
        "wartezeiten": wartezeiten,
        "durchlaufzeiten": durchlaufzeiten,
        "schritt_avg_max": schritt_avg_max,
        "langsamster_schritt": langsamster_schritt,
        "vorgang_schritte": vorgang_schritte,
    }


if __name__ == "__main__":
    ergebnisse = analyse_prozesse(daten)
    print("Prozessübersicht")
    print("=" * 72)
    print(
        f"{'Vorgang':<8} {'Schritt':<14} "
        f"{'Bearb.':>8} {'Warte':>8} {'Status':<18}"
    )
    print("-" * 72)
    for vorgang, schritte in sorted(ergebnisse["vorgang_schritte"].items()):
        for index, (schritt, start, ende) in enumerate(schritte):
            dauer = (ende - start).total_seconds() / 60
            if index < len(schritte) - 1:
                naechster_start = schritte[index + 1][1]
                warte = (naechster_start - ende).total_seconds() / 60
            else:
                warte = 0.0

            is_überschritten = (
                ergebnisse["durchlaufzeiten"][vorgang] > DURCHLAUF_GRENZE
                and index == len(schritte) - 1
            )
            status = "Überschritten" if is_überschritten else "OK"
            print(
                f"{vorgang:<8} {schritt:<14} {dauer:>8.1f} "
                f"{warte:>8.1f} {status:<18}"
            )

    print("\nGesamtdurchlaufzeiten je Vorgang")
    print("-" * 40)
    for vorgang, dauer in sorted(ergebnisse["durchlaufzeiten"].items()):
        status = "Überschritten" if dauer > DURCHLAUF_GRENZE else "OK"
        print(f"{vorgang:<8} {dauer:>8.1f} Min  {status}")

    print("\nDurchschnittliche & maximale Zeiten je Schritt")
    print("-" * 44)
    for schritt, stats in ergebnisse["schritt_avg_max"].items():
        avg = stats["avg"]
        max_ = stats["max"]
        print(
            f"{schritt:<14} Ø {avg:>5.1f} Min  Max {max_:>5.1f} Min"
        )

    print("\nLangsamster Schritt (nach Durchschnitt)")
    print("-" * 36)
    schritt, stats = ergebnisse["langsamster_schritt"]
    print(f"{schritt:<14} Ø {stats['avg']:>5.1f} Min")
    with open("ausgabe.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(
            ["Vorgang", "Schritt", "Bearbeitungszeit", "Wartezeit", "Status"]
        )
        for vorgang, schritte in sorted(
            ergebnisse["vorgang_schritte"].items()
        ):
            for index, (schritt, start, ende) in enumerate(schritte):
                dauer = (ende - start).total_seconds() / 60
                if index < len(schritte) - 1:
                    naechster_start = schritte[index + 1][1]
                    warte = (naechster_start - ende).total_seconds() / 60
                else:
                    warte = 0.0

                is_exceeded = (
                    ergebnisse["durchlaufzeiten"][vorgang]
                    > DURCHLAUF_GRENZE
                    and index == len(schritte) - 1
                )
                status = "Überschritten" if is_exceeded else "OK"
                row = [
                    vorgang,
                    schritt,
                    round(dauer, 1),
                    round(warte, 1),
                    status,
                ]
                writer.writerow(row)
