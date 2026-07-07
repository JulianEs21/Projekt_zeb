#!/usr/bin/env python3
"""
Auswertung einer internen anonymen Umfrage
"""

import sys
try:
    import pandas as pd
except ImportError:
    print("pandas is required. Install with: pip install pandas")
    sys.exit(1)

try:
    import numpy as np
except ImportError:
    print("numpy is required. Install with: pip install numpy")
    sys.exit(1)

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("matplotlib is required. Install with: pip install matplotlib")
    sys.exit(1)

# ----------------
# 1.fiktive Beispieldaten erzeugen
# ----------------
np.random.seed(42)  # Reproduzierbarkeit

teams = list(range(1, 11))
fragen = [
    "Kommunikation im Team",
    "Arbeitsumgebung",
    "Führung & Feedback",
    "Work-Life-Balance",
    "Weiterbildungsmöglichkeiten",
]

# Zufällige Bewertungen (inklusive absichtlich fehlerhafte Werte)
daten = []
for team in teams:
    for frage in fragen:
        bewertung = np.random.choice([1, 2, 3, 4, 5, None, 6])  # 6 = ungültig
        daten.append({"Team": team, "Frage": frage, "Bewertung": bewertung})

# Alle Daten in einem DataFrame zusammenfassen
df = pd.DataFrame(daten, columns=["Team", "Frage", "Bewertung"])

print("=== Rohdaten ===")
print(df)

# Fehlende Werte anzeigen
fehlende = df[df["Bewertung"].isna()]
print(f"\nFehlende Bewertungen:\n{fehlende}")

# Ungültige Werte prüfen (außerhalb 1-5)
ungueltig = df[df["Bewertung"].notna() & ~df["Bewertung"].between(1, 5)]
print(f"\nUngültige Bewertungen:\n{ungueltig}")

# Nur gültige Bewertungen behalten
df = df[df["Bewertung"].between(1, 5)]

# ----------------
# 3. Statistische Auswertungen
# ----------------
# Gesamtdurchschnitt
gesamt_durchschnitt = df["Bewertung"].mean()
print(f"\nGesamtdurchschnitt: {gesamt_durchschnitt:.2f}")

# Median pro Frage
median_pro_frage = df.groupby("Frage")["Bewertung"].median()
print("\nMedian pro Frage:")
print(median_pro_frage)

# Durchschnitt je Team
durchschnitt_pro_team = df.groupby("Team")["Bewertung"].mean()
print("\nDurchschnitt je Team:")
print(durchschnitt_pro_team)

# Stärkste & schwächste Frage
durchschnitt_pro_frage = df.groupby("Frage")["Bewertung"].mean()
staerkste_frage = durchschnitt_pro_frage.idxmax()
schwaechste_frage = durchschnitt_pro_frage.idxmin()
print(
    f"\nStärkste Frage: {staerkste_frage} "
    f"({durchschnitt_pro_frage.max():.2f})"
)
print(f"Schwächste Frage: {schwaechste_frage} "
      f"({durchschnitt_pro_frage.min():.2f})")

# ----------------
# 4. Visualisierung
# ----------------
plt.figure(figsize=(10, 6))
durchschnitt_pro_frage.sort_values().plot(
    kind="barh", color="skyblue", edgecolor="black"
)
plt.title("Durchschnittsbewertung pro Frage")
plt.ylabel("Durchschnitt (1-5)")
plt.ylim(1, 5)
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()
plt.show()
