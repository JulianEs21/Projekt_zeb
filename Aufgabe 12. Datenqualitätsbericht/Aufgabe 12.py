#!/usr/bin/env python3
"""
Filialdaten und Qualitätsprüfung und Bereinigung
"""

import os
from datetime import datetime

import numpy as np
import pandas as pd


# -----------------------------
# 1. Dateizugriff
# -----------------------------
def generate_sample_data(file_path):
    """Erzeugt fiktive Filialdaten mit typischen Fehlern."""
    np.random.seed(42)
    data = {
        "filial_id": [1, 2, 2, 4, 5, 6, 7, 8, 9, 10],
        "name": [
            "Filiale A",
            "Filiale B",
            None,
            "Filiale D",
            "Filiale E",
            "Filiale F",
            "Filiale G",
            "Filiale H",
            "Filiale I",
            "Filiale J",
        ],
        "plz": [
            "10115",
            "9999",
            "ABCDE",
            "80331",
            "20095",
            "1234",
            "50667",
            None,
            "70173",
            "01067",
        ],
        "mitarbeiter": [10, -5, 8, 15, 0, 20, -1, 12, 5, 7],
        "eroeffnung": [
            "2020-01-15",
            "2019-05-20",
            "2021-13-01",
            "2018-07-10",
            "2017-02-30",
            "2016-03-15",
            "2015-11-05",
            None,
            "2014-06-25",
            "2013-09-12",
        ],
    }
    df = pd.DataFrame(data)
    df.to_csv(file_path, index=False, encoding="utf-8")
    print(f"Beispieldatei erstellt: {file_path}")
    return df


def load_data(file_path):
    """Lädt CSV-Datei in DataFrame."""
    return pd.read_csv(file_path, dtype=str)


def save_data(df, file_path):
    """Speichert DataFrame als CSV."""
    df.to_csv(file_path, index=False, encoding="utf-8")


# -----------------------------
# 2. Prüfregeln
# -----------------------------
def check_missing_values(df):
    mask = df.isna() | (df.astype(str) == "")
    return mask.any(axis=1), mask


def check_duplicate_ids(df):
    mask = df.duplicated(subset=["filial_id"], keep=False)
    return mask, None


def check_invalid_plz(df):
    mask = ~df["plz"].astype(str).str.match(r"^\d{5}$")
    return mask, None


def check_negative_employees(df):
    mask = pd.to_numeric(df["mitarbeiter"], errors="coerce") < 0
    return mask, None


def check_invalid_dates(df):
    def is_invalid_date(value):
        if pd.isna(value):
            return True
        try:
            datetime.strptime(str(value), "%Y-%m-%d")
            return False
        except ValueError:
            return True

    mask = df["eroeffnung"].apply(is_invalid_date)
    return mask, None


# -----------------------------
# 3. Berichtserzeugung
# -----------------------------
def generate_report(df, checks):
    report = []
    total_rows = len(df)
    for name, func in checks.items():
        mask, _ = func(df)
        count = int(mask.sum())
        percent = (count / total_rows) * 100 if total_rows else 0
        example_ids = df.loc[mask, "filial_id"].head(3).tolist()
        report.append(
            {
                "Regel": name,
                "Fehleranzahl": count,
                "Fehleranteil (%)": round(percent, 2),
                "Beispiel-IDs": example_ids,
            }
        )
    return pd.DataFrame(report)


# -----------------------------
# 4. Bereinigung
# -----------------------------
def clean_data(df, checks, log_file):
    df_clean = df.copy()
    changes = []

    mask, missing_mask = checks["Fehlende Werte"](df_clean)
    for col in df_clean.columns:
        for idx in df_clean.index[missing_mask[col].to_numpy()]:
            old_val = df_clean.at[idx, col]
            df_clean.at[idx, col] = "UNBEKANNT"
            changes.append((idx, col, old_val, "UNBEKANNT"))

    mask, _ = checks["Doppelte IDs"](df_clean)
    duplicate_indices = df_clean.index[mask.to_numpy()][1:]
    for idx in duplicate_indices:
        old_val = df_clean.at[idx, "filial_id"]
        changes.append((idx, "filial_id", old_val, "ENTFERNT"))
    df_clean = df_clean.drop(index=duplicate_indices)

    mask, _ = checks["Ungültige PLZ"](df_clean)
    for idx in df_clean.index[mask.to_numpy()]:
        old_val = df_clean.at[idx, "plz"]
        df_clean.at[idx, "plz"] = "00000"
        changes.append((idx, "plz", old_val, "00000"))

    mask, _ = checks["Negative Mitarbeiterzahlen"](df_clean)
    for idx in df_clean.index[mask.to_numpy()]:
        old_val = df_clean.at[idx, "mitarbeiter"]
        new_val = str(abs(int(old_val)))
        df_clean.at[idx, "mitarbeiter"] = new_val
        changes.append((idx, "mitarbeiter", old_val, new_val))

    mask, _ = checks["Ungültige Datumswerte"](df_clean)
    for idx in df_clean.index[mask.to_numpy()]:
        old_val = df_clean.at[idx, "eroeffnung"]
        df_clean.at[idx, "eroeffnung"] = "1900-01-01"
        changes.append((idx, "eroeffnung", old_val, "1900-01-01"))

    with open(log_file, "w", encoding="utf-8") as f:
        f.write("Index,Spalte,Altwert,Neu\n")
        for idx, col, old, new in changes:
            f.write(f"{idx},{col},{old},{new}\n")

    return df_clean


# -----------------------------
# 5. Hauptprogramm
# -----------------------------
def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    raw_file = os.path.join(base_dir, "filialdaten_raw.csv")
    clean_file = os.path.join(base_dir, "filialdaten_clean.csv")
    log_file = os.path.join(base_dir, "bereinigung_protokoll.csv")

    generate_sample_data(raw_file)
    df = load_data(raw_file)

    checks = {
        "Fehlende Werte": check_missing_values,
        "Doppelte IDs": check_duplicate_ids,
        "Ungültige PLZ": check_invalid_plz,
        "Negative Mitarbeiterzahlen": check_negative_employees,
        "Ungültige Datumswerte": check_invalid_dates,
    }

    report = generate_report(df, checks)
    print(report.to_string(index=False))

    cleaned_df = clean_data(df, checks, log_file)
    save_data(cleaned_df, clean_file)
    print(f"Bereinigte Datei gespeichert: {clean_file}")
    print(f"Änderungsprotokoll gespeichert: {log_file}")


if __name__ == "__main__":
    main()
