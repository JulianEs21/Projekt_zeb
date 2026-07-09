#!/usr/bin/env python3
"""
Dateianalyse-Skript

Beschreibung:
- Durchsucht einen gewählten Ordner inklusive Unterordner
- Ermittelt Dateityp, Größe, Änderungsdatum
- Berechnet SHA-256 Hashwert
- Erkennt mögliche Duplikate anhand identischer Hashwerte
- Erstellt Statistik nach Dateityp
- Exportiert Ergebnisse als CSV
- Löscht oder verschiebt keine Daten
"""

import os
import sys
import csv
import hashlib
from datetime import datetime
from collections import defaultdict
from tqdm import tqdm  # Fortschrittsanzeige
from colorama import Fore, init as colorama_init
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

# Colorama initialisieren (für Windows wichtig)
colorama_init(autoreset=True)

# ------------------------------
# Hilfsfunktionen
# ------------------------------

def berechne_hash(dateipfad, blockgroesse=65536):
    """Berechnet den SHA-256 Hash einer Datei."""
    sha256 = hashlib.sha256()
    try:
        with open(dateipfad, "rb") as f:
            for block in iter(lambda: f.read(blockgroesse), b""):
                sha256.update(block)
        return sha256.hexdigest()
    except (PermissionError, FileNotFoundError) as e:
        print(Fore.YELLOW + f"[WARNUNG] Datei nicht lesbar: {dateipfad} ({e})")
        return None


def ermittle_dateityp(dateiname):
    """Bestimmt den Dateityp anhand der Dateiendung."""
    _, ext = os.path.splitext(dateiname)
    return ext.lower() if ext else "ohne_endung"

def zaehle_alle_dateien(startordner):
    """Zählt alle Dateien im Ordner (für Fortschrittsanzeige)."""
    count = 0
    for _, _, dateien in os.walk(startordner):
        count += len(dateien)
    return count


def analysiere_ordner(startordner):
    """Durchsucht den Ordner und sammelt Dateiinformationen."""
    daten = []
    gesamt = zaehle_alle_dateien(startordner)
    
    with tqdm(total=gesamt, desc="Analysiere Dateien", unit="Dateien") as pbar:
        for wurzel, _, dateien in os.walk(startordner):
            for datei in dateien:
                pfad = os.path.join(wurzel, datei)
                try:
                    stat = os.stat(pfad)
                    dateityp = ermittle_dateityp(datei)
                    groesse = stat.st_size
                    aenderungsdatum = datetime.fromtimestamp(stat.st_mtime).isoformat()
                    hashwert = berechne_hash(pfad)
                    
                    if hashwert:
                        daten.append({
                            "Pfad": pfad,
                            "Dateiname": datei,
                            "Dateityp": dateityp,
                            "Größe_Bytes": groesse,
                            "Änderungsdatum": aenderungsdatum,
                            "SHA256": hashwert                                          
                        })  
                except (PermissionError, FileNotFoundError) as e:
                    print(Fore.YELLOW + f"[WARNUNG] Datei übersprungen: {pfad} ({e})")
                pbar.update(1)
    return daten 

def finde_duplikate(daten):
    """Findet Duplikate anhand identischer Hashwerte."""
    hash_map = defaultdict(list)
    for eintrag in daten:
        hash_map[eintrag["SHA256"]].append(eintrag["Pfad"])
    return {h: p for h, p in hash_map.items() if len(p) > 1} 

def statistik_nach_typ(daten):
    """Erstellt eine Statistik nach Dateityp."""
    statistik = defaultdict(int)
    for eintrag in daten:
        statistik[eintrag["Dateityp"]] += 1
    return dict(statistik)


def drucke_grafische_statistik(statistik):
    """Gibt eine einfache Balkengrafik für die Statistik aus."""
    print(Fore.CYAN + "[INFO] Grafische Statistik nach Dateityp:")
    if not statistik:
        print("  (keine Daten)")
        return

    max_anzahl = max(statistik.values())
    for typ, anzahl in sorted(statistik.items(), key=lambda x: x[1], reverse=True):
        breite = int((anzahl / max_anzahl) * 40) if max_anzahl else 0
        balken = "#" * breite
        print(f"  {typ:<15} | {balken:<40} {anzahl}")


def erstelle_diagramm(statistik, dateiname="dateityp_grafik.png"):
    """Erstellt ein Balkendiagramm als PNG-Datei."""
    if not statistik:
        print(Fore.YELLOW + "[INFO] Kein Diagramm erstellt: keine Daten.")
        return None

    sortierte_daten = sorted(statistik.items(), key=lambda x: x[1], reverse=True)[:10]
    labels = [typ for typ, _ in sortierte_daten]
    werte = [anzahl for _, anzahl in sortierte_daten]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar(labels, werte, color="#4C78A8")
    ax.set_title("Dateityp-Verteilung")
    ax.set_ylabel("Anzahl Dateien")
    ax.set_xlabel("Dateityp")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    fig.savefig(dateiname, dpi=200)
    plt.close(fig)

    print(Fore.GREEN + f"[OK] Diagramm erstellt: {dateiname}")
    try:
        os.startfile(dateiname)
    except (AttributeError, OSError):
        pass
    return dateiname


def exportiere_csv(daten, dateiname="analyse_ergebnis.csv"):
    """Exportiert die gesammelten Daten als CSV."""
    if not daten:
        print(Fore.YELLOW + "[INFO] Keine Daten zum Exportieren.")
        return
    feldnamen = list(daten[0].keys())
    with open(dateiname, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=feldnamen)
        writer.writeheader()
        writer.writerows(daten)
    print(Fore.GREEN + f"[OK] CSV-Datei erstellt: {dateiname}")

# -------------------------------
# Hauptprogramm
# -------------------------------

def main():
    if len(sys.argv) != 2:
        print(Fore.RED + f"Verwendung: python {os.path.basename(__file__)} <Ordnerpfad>")
        sys.exit(1)

    ordner = sys.argv[1]
    if not os.path.isdir(ordner):
        print(Fore.RED + f"[FEHLER] Ungültiger Ordner: {ordner}")
        sys.exit(1)
        
    print(Fore.CYAN + f"[INFO] Starte Analyse von: {ordner}")
    daten = analysiere_ordner(ordner)
    
    print(Fore.CYAN + f"[INFO] {len(daten)} Dateien analysiert.")
     
    duplikate = finde_duplikate(daten)
    if duplikate:
        print(Fore.MAGENTA + f"[INFO] {len(duplikate)} mögliche Duplikat-Gruppen gefunden.")
    else:
        print(Fore.GREEN + "[INFO] Keine Duplikate gefunden.")
        
    statistik = statistik_nach_typ(daten)
    print(Fore.CYAN + "[INFO] Statistik nach Dateityp:")
    print("  Typ            Anzahl")
    print("  -------------  -------")
    for typ, anzahl in sorted(statistik.items(), key=lambda x: x[1], reverse=True):
        print(f"  {typ:<13} {anzahl:>7}")

    drucke_grafische_statistik(statistik)
    erstelle_diagramm(statistik)
    exportiere_csv(daten)
      
if __name__ == "__main__":
    main()
