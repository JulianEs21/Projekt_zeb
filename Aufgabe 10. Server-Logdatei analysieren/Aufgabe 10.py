#!/usr/bin/env python3
"""
Einträge je Log-Level zählen, Zeitstempel und Meldung extrahieren,
alle Meldungen mit Error-Level finden, langsame Anfragen anhand von
Millisekunden erkennen und Stunden mit den meisten Fehlern ausgeben.
Datei zeilenweise verarbeiten und als CSV-Datei ausgeben.
Eingabe: Logdatei mit Einträgen in der Form: Zeitstempel, Log-Level,
Meldung, Millisekunden
Ausgabe: CSV-Datei mit Zeilendetails und separater Zusammenfassung
"""

import csv
import sys
from collections import Counter
from datetime import datetime

# Konfiguration
DEFAULT_SLOW_THRESHOLD_MS = 300
# Millisekunden, ab denen eine Anfrage als langsam gilt
DEFAULT_INPUT_FILE = "logdatei.txt"
DEFAULT_OUTPUT_FILE = "auswertung.csv"


def parse_log_line(line):
    """Parst eine Logzeile in ihre Bestandteile."""
    try:
        stripped = line.strip()
        if not stripped:
            return None
        # Format: Zeitstempel,Log-Level,Meldung,Millisekunden
        timestamp_str, rest = stripped.split(",", 1)
        log_level, message_and_ms = rest.split(",", 1)
        message, milliseconds_str = message_and_ms.rsplit(",", 1)

        timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
        milliseconds = int(milliseconds_str.strip().rstrip("ms"))
        return (
            timestamp,
            message.strip(),
            log_level.strip().upper(),
            milliseconds,
        )
    except ValueError:
        return None  # Ungültige Zeile


def parse_arguments():
    """Liest Eingabe-, Ausgabe-Datei und Schwellwert aus den Argumenten."""
    input_file = DEFAULT_INPUT_FILE
    output_file = DEFAULT_OUTPUT_FILE
    slow_threshold_ms = DEFAULT_SLOW_THRESHOLD_MS

    args = sys.argv[1:]
    if len(args) >= 1:
        input_file = args[0]
    if len(args) >= 2:
        output_file = args[1]
    if len(args) == 3:
        try:
            slow_threshold_ms = int(args[2])
        except ValueError:
            print(
                "Fehler: Der Schwellenwert für langsame Anfragen muss eine "
                "ganze Zahl sein."
            )
            sys.exit(1)
    if len(args) > 3:
        print(
            "Verwendung: python Aufgabe 10.py "
            "[eingabedatei] [ausgabedatei] [slow_threshold_ms]"
        )
        sys.exit(1)

    return input_file, output_file, slow_threshold_ms


def main():
    input_file, output_file, slow_threshold_ms = parse_arguments()
    log_level_counts = Counter()
    error_messages = []
    slow_requests = []
    error_hours = Counter()

    parsed_entries = []

    try:
        with open(input_file, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                parsed = parse_log_line(line)
                if not parsed:
                    continue

                timestamp, message, log_level, milliseconds = parsed

                log_level_counts[log_level] += 1

                is_error = log_level == "ERROR"
                if is_error:
                    error_messages.append((timestamp, message))
                    error_hours[timestamp.hour] += 1

                is_slow = milliseconds > slow_threshold_ms
                if is_slow:
                    slow_requests.append((timestamp, message, milliseconds))

                parsed_entries.append({
                    "Log-Level": log_level,
                    "Zeitstempel": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                    "Meldung": message,
                    "Millisekunden": milliseconds,
                    "Error": "Ja" if is_error else "Nein",
                    "Langsam": "Ja" if is_slow else "Nein",
                })

    except FileNotFoundError:
        print(f"Fehler: Eingabedatei '{input_file}' nicht gefunden.")
        sys.exit(1)

    top_error_hour = error_hours.most_common()

    # CSV-Ausgabe
    with open(output_file, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)

        # Detailzeilen je Logdatei-Eintrag
        writer.writerow(
            [
                "Log-Level",
                "Zeitstempel",
                "Meldung",
                "Millisekunden",
                "Error",
                "Langsam",
            ]
        )
        for entry in parsed_entries:
            writer.writerow([
                entry["Log-Level"],
                entry["Zeitstempel"],
                entry["Meldung"],
                entry["Millisekunden"],
                entry["Error"],
                entry["Langsam"],
            ])

        # Zusammenfassung der Auswertung
        log_level_summary = "; ".join(
            [f"{level}: {count}" for level, count in log_level_counts.items()]
        )
        error_messages_summary = "; ".join(
            [
                f"{ts.strftime('%Y-%m-%d %H:%M:%S')} - {msg}"
                for ts, msg in error_messages
            ]
        )
        slow_requests_summary = "; ".join(
            [
                f"{ts.strftime('%Y-%m-%d %H:%M:%S')} - {msg} ({ms} ms)"
                for ts, msg, ms in slow_requests
            ]
        )
        error_hours_summary = "; ".join(
            [f"{hour}:00 - {count} Fehler" for hour, count in top_error_hour]
        )

        writer.writerow([])
        writer.writerow(["Zusammenfassung", "Wert"])
        writer.writerow(["Einträge je Log-Level", log_level_summary])
        writer.writerow(["Error-Level-Meldungen", error_messages_summary])
        writer.writerow(["Langsame Anfragen", slow_requests_summary])
        writer.writerow(
            ["Stunden mit den meisten Fehlern", error_hours_summary]
        )

    print(f"Auswertung abgeschlossen. CSV gespeichert unter: {output_file}")


if __name__ == "__main__":
    main()
