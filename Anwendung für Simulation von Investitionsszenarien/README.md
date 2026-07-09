## Investitions-Simulator

Mein Projekt simuliert die Entwicklung von Investitionen in verschiedene Anlageklassen (Aktien, Anleihen, Immobilien) und stellt die jährliche Entwicklung in einer tabellarischen Grafik dar.

### Ziele
- Simuliere die Renditeentwicklung unter Berücksichtigung von Durchschnittsrendite und Volatilität (stochastisch).
- Erzeuge eine Konsolen- und eine JavaFX-GUI-Variante.

### Projektstruktur
- `Skript.java` — Konsolen-Frontend (nutzt die modularen Klassen).
- `Investment.java`, `Stock.java`, `Bond.java`, `RealEstate.java` — OOP-Modell der Anlageklassen.
- `Simulator.java` — Simulationslogik (führt für jede Anlage mehrere Jahre durch).
- `InvestmentApp.java` — JavaFX-GUI mit Eingabefeldern und `LineChart` zur Visualisierung.
- `README.md` 

### Voraussetzungen
- Java JDK (11+ empfohlen).
- Für die GUI: OpenJFX (JavaFX) passend zur JDK-Version.

## Kompilieren & Ausführen

### 1. Konsole
Wechsle in den Projektordner und kompiliere die Klassen:

```powershell
cd "C:\Users\Julian.Schraeder\Documents\Projekt_zeb\Anwendung für Simulation von Investitionsszenarien"
javac *.java
```

Konsolenbeispiel mit Argumenten (`Betrag` `Jahre` `Klassen`):

```powershell
java Skript 10000 5 "aktien,anleihen"
```

Ohne Argumente verwendet das Programm Standardwerte (Betrag=10000, Jahre=5, Aktien+Anleihen).

### 2. GUI (JavaFX)
Für die grafische Oberfläche benötigt man OpenJFX. Vorgehen (Windows PowerShell):

1. Lade OpenJFX herunter und entpacke das SDK (z. B. von https://gluonhq.com/products/javafx/). Merke dir den Pfad zum `lib`-Ordner, z. B. `C:\javafx-sdk-21\lib`.

2. (Optional) Kompilieren mit JavaFX-Modulen:

```powershell
$env:PATH_TO_FX = 'C:\javafx-sdk-21\lib'
javac --module-path $env:PATH_TO_FX --add-modules javafx.controls,javafx.fxml *.java
```

3. GUI starten:

```powershell
java --module-path $env:PATH_TO_FX --add-modules javafx.controls,javafx.fxml InvestmentApp
```
## terminal command:
javac "Anwendung für Simulation von Investitionsszenarien\InvestmentApp.java" "Anwendung für Simulation von Investitionsszenarien\Investment.java" "Anwendung für Simulation von Investitionsszenarien\Simulator.java" "Anwendung für Simulation von Investitionsszenarien\Stock.java" "Anwendung für Simulation von Investitionsszenarien\Bond.java" "Anwendung für Simulation von Investitionsszenarien\RealEstate.java" "Anwendung für Simulation von Investitionsszenarien\InvestmentConsoleApp.java"; java -cp "Anwendung für Simulation von Investitionsszenarien" InvestmentApp

Hinweis: Unter Windows CMD statt PowerShell nutze `set` und `%PATH_TO_FX%`.

## Wichtige Komponenten (Kurz erklärt)
- `Investment` — abstrakte Basisklasse mit `averageReturn` und `volatility` sowie `simulateAnnualReturn(Random)`.
- `Stock`, `Bond`, `RealEstate` — konkrete Implementierungen mit voreingestellten Parametern.
- `Simulator.simulate(amount, years, investments, seed)` — führt die Simulation für jede Anlage durch und gibt eine `Map<String,double[]>` zurück (Werte für Jahr 0..years). `seed` kann für reproduzierbare Läufe gesetzt werden (oder `null`).
- `Skript` — Konsolen-Frontend: Eingaben validieren, CLI-Argumente, tabellarische Ausgabe.
- `InvestmentApp` — JavaFX-GUI: Eingaben (Betrag, Jahre, Auswahl), `Simulieren`-Button und Chart.

## Anforderungen — Abgleich
- Eingaben (Betrag, Laufzeit, Anlageklassen): erfüllt (Konsole & GUI).
- Tabellarische jährliche Ausgabe: erfüllt (Konsole) und grafisch (GUI).
- Eingabevalidierung: positive Werte werden geprüft; nicht erkannte Klassen werden gemeldet.
- Mindestanlageklassen: Aktien, Anleihen, Immobilien — vorhanden.
- Stochastik/Volatilität: `Random.nextGaussian()` wird verwendet.
- Fehlerbehandlung: ungültige Werte führen zu Meldungen statt Absturz.
- OOP-Prinzipien: Basisklasse + Subklassen verwendet.

## Erweiterungsmöglichkeiten
- Reproduzierbare Runs: `seed`-Parameter in `Simulator` nutzen.
- CSV/JSON-Export der Ergebnisse.
- Monte-Carlo-Analyse mit Konfidenzintervallen.
- GUI-Erweiterungen: Tabelle, Exportbutton, Einstellbarer Seed.

## Beispiele
- Konsolenlauf (Standard):

```powershell
java Skript
```

- Konsolenlauf mit Parametern:

```powershell
java Skript 15000 10 "aktien,immobilien"
```

- GUI-Start (PowerShell):

```powershell
$env:PATH_TO_FX = 'C:\javafx-sdk-21\lib'
java --module-path $env:PATH_TO_FX --add-modules javafx.controls,javafx.fxml InvestmentApp
```



