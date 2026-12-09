# Ausgaben-Tracker – Persönlicher Expense Tracker

Ein Python-basiertes Kommandozeilenprogramm zur Erfassung, Speicherung und Auswertung persönlicher Ausgaben.

## 1. Projektziel

Ziel dieses Projekts ist es, grundlegende Programmierkenntnisse praktisch anzuwenden und den Einsatz von Software zur strukturierten Verarbeitung und Analyse wirtschaftlicher Daten zu erproben.

Das Programm ermöglicht es, persönliche Ausgaben zu erfassen, in einer CSV-Datei zu speichern und nach Kategorien auszuwerten.

## 2. Funktionen

- **Ausgaben erfassen:** Eingabe von Datum, Kategorie, Beschreibung und Betrag.
- **Daten speichern:** Speicherung der Ausgaben in einer CSV-Datei im UTF-8-Format.
- **Ausgaben analysieren:** Berechnung der Gesamtausgaben und der Ausgaben pro Kategorie.
- **Ergebnisse visualisieren:** Anzeige der Ausgabenanteile mit Beträgen, Prozentwerten und einfachen Balkendiagrammen im Terminal.
- **Eingaben überprüfen:** Validierung von Benutzereingaben und grundlegende Fehlerbehandlung.

## 3. Technische Umsetzung

- **Programmiersprache:** Python 3
- **Datenverarbeitung:** `csv`
- **Datumsverarbeitung:** `datetime`
- **Betragsberechnung:** `decimal.Decimal`
- **Dateiverwaltung:** `pathlib`
- **Tests:** `unittest`
- **Versionsverwaltung:** Git und GitHub

Das Projekt verwendet ausschließlich Module aus der Python-Standardbibliothek. Es sind keine externen Python-Pakete erforderlich.

## 4. Projektstruktur

```text
Ausgaben-Tracker/
│
├── main.py
├── ausgaben_tracker.py
├── data/
│   └── ausgaben.csv
├── tests/
│   └── test_ausgaben_tracker.py
├── .gitignore
└── README.md
```

## 5. Installation und Ausführung

Voraussetzung: Python 3 ist installiert.

Repository herunterladen oder klonen:

```bash
git clone https://github.com/arialii-2001/Ausgaben-Tracker-.git
cd Ausgaben-Tracker-
```

Programm starten:

```bash
python main.py
```

Unter Windows kann alternativ folgender Befehl verwendet werden:

```powershell
py main.py
```

## 6. Tests

Die automatisierten Tests können mit folgendem Befehl ausgeführt werden:

```bash
python -m unittest discover -s tests -v
```

Die Tests überprüfen unter anderem:

- die Berechnung der Gesamtausgaben,
- die Berechnung der Ausgaben nach Kategorien,
- das Verhalten bei einer leeren Ausgabenliste.

## 7. Beispiel einer Auswertung

```text
Ausgabenübersicht
===================================

612.50 €
Gesamtausgaben · 13 Buchungen

essen
234.50 €
38.3%

verkehr
91.00 €
14.9%

sonstiges
287.00 €
46.9%
```

## 8. Weiterentwicklung und Lernerfahrungen

Während der Entwicklung habe ich mich insbesondere mit folgenden Themen beschäftigt:

- Strukturierung eines Python-Projekts in mehrere Module.
- Verarbeitung und Validierung von CSV-Daten.
- Umgang mit Zeichencodierung (UTF-8) und Datenbereinigung.
- Schreiben und Ausführen automatisierter Unit-Tests.
- Verwendung von Git zur Versionsverwaltung und GitHub zur Veröffentlichung des Projekts.

Dieses Projekt wird kontinuierlich weiterentwickelt.
