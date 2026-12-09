
import csv
from pathlib import Path
from datetime import date
from decimal import Decimal, InvalidOperation


# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATEI_NAME = DATA_DIR / "ausgaben.csv"

FELDER = ["datum", "kategorie", "beschreibung", "betrag"]


# --------------------- Ausgabenübersicht
# ===================================
#
# 612.50 €
# Gesamtausgaben · 13 Buchungen
#
#
# essen
# 234.50 €
# 38.3%
# ███████████████████
#
# verkehr
# 91.00 €
# 14.9%
# ███████
#
# sonstiges
# 287.00 €
# 46.9%
# ████████████████████-----------------------------
# Data storage
# --------------------------------------------------

def sicherstellen_kopfzeile(dateipfad=DATEI_NAME):
    """Create the data directory and CSV header if necessary."""

    dateipfad = Path(dateipfad)
    dateipfad.parent.mkdir(parents=True, exist_ok=True)

    if not dateipfad.exists() or dateipfad.stat().st_size == 0:
        with open(dateipfad, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(FELDER)


def ausgaben_laden(dateipfad=DATEI_NAME):
    """Load expenses from CSV and validate the file structure."""

    dateipfad = Path(dateipfad)

    if not dateipfad.exists():
        return []

    with open(dateipfad, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != FELDER:
            raise ValueError("Ungültige CSV-Kopfzeile.")

        ausgaben = []

        for nummer, zeile in enumerate(reader, start=2):
            try:
                betrag = Decimal(zeile["betrag"])

                if not betrag.is_finite() or betrag <= 0:
                    raise ValueError()

                datum = date.fromisoformat(zeile["datum"])

                if not zeile["kategorie"].strip():
                    raise ValueError()

                if not zeile["beschreibung"].strip():
                    raise ValueError()

                ausgaben.append({
                    "datum": datum.isoformat(),
                    "kategorie": zeile["kategorie"].strip().lower(),
                    "beschreibung": zeile["beschreibung"].strip(),
                    "betrag": betrag
                })

            except (ValueError, InvalidOperation, TypeError, AttributeError):
                raise ValueError(
                    f"Ungültige Daten in CSV-Zeile {nummer}."
                )

        return ausgaben


def ausgabe_speichern(ausgabe, dateipfad=DATEI_NAME):
    """Save one expense to CSV."""

    sicherstellen_kopfzeile(dateipfad)

    with open(dateipfad, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        writer.writerow([
            ausgabe["datum"],
            ausgabe["kategorie"],
            ausgabe["beschreibung"],
            str(ausgabe["betrag"])
        ])


# --------------------------------------------------
# Input validation
# --------------------------------------------------

def nicht_leere_eingabe(prompt):
    """Ask for a non-empty input."""

    while True:
        wert = input(prompt).strip()

        if wert:
            return wert

        print("Diese Eingabe darf nicht leer sein.")


def betrag_eingeben():
    """Validate a positive monetary amount."""

    while True:
        text = input("Betrag eingeben (z. B. 12.50): ").strip()

        try:
            betrag = Decimal(text)

            if not betrag.is_finite() or betrag <= 0:
                print("Der Betrag muss größer als 0 sein.")
                continue

            if betrag.as_tuple().exponent < -2:
                print("Bitte maximal zwei Nachkommastellen eingeben.")
                continue

            return betrag

        except InvalidOperation:
            print("Bitte eine gültige Zahl eingeben.")


# --------------------------------------------------
# Expense management
# --------------------------------------------------

def ausgabe_hinzufuegen():
    """Collect and save a new expense."""

    heute = date.today().isoformat()

    kategorie = nicht_leere_eingabe(
        "Kategorie (essen/verkehr/sonstiges): "
    ).lower()

    beschreibung = nicht_leere_eingabe("Beschreibung: ")

    betrag = betrag_eingeben()

    ausgabe = {
        "datum": heute,
        "kategorie": kategorie,
        "beschreibung": beschreibung,
        "betrag": betrag
    }

    ausgabe_speichern(ausgabe)

    print("Ausgabe erfolgreich gespeichert!")


# --------------------------------------------------
# Expense analysis
# --------------------------------------------------

def ausgaben_auswerten(ausgaben):
    """Calculate total expenses and category totals."""

    gesamt = Decimal("0.00")
    nach_kategorie = {}

    for ausgabe in ausgaben:
        betrag = ausgabe["betrag"]
        kategorie = ausgabe["kategorie"]

        gesamt += betrag

        nach_kategorie[kategorie] = (
            nach_kategorie.get(kategorie, Decimal("0.00")) + betrag
        )

    return gesamt, nach_kategorie

def ausgabenuebersicht_anzeigen(ausgaben):
    gesamtbetrag, kategorien = ausgaben_auswerten(ausgaben)

    anzahl = len(ausgaben)

    print("\n" + "=" * 35)
    print("         Ausgabenübersicht")
    print("=" * 35)

    print(f"\n{gesamtbetrag:.2f} €")
    print(f"Gesamtausgaben · {anzahl} Buchungen\n")

    if gesamtbetrag == 0:
        print("Noch keine Ausgaben vorhanden.")
        return

    for kategorie, betrag in kategorien.items():
        prozent = betrag / gesamtbetrag * 100

        balken_laenge = round(prozent / 2)
        balken = "█" * balken_laenge

        print(f"\n{kategorie}")
        print(f"{betrag:.2f} €")
        print(f"{prozent:.1f}%")
        print(balken)

    print("\n" + "=" * 35)

def zusammenfassung_anzeigen():
    """Display an expense summary."""

    try:
        ausgaben = ausgaben_laden()
        ausgabenuebersicht_anzeigen(ausgaben)

    except (OSError, ValueError) as fehler:
        print(f"Fehler beim Lesen der Daten: {fehler}")


# --------------------------------------------------
# Main menu
# --------------------------------------------------

def hauptmenue():
    while True:
        print("\n===== Ausgaben-Tracker =====")
        print("1) Ausgabe hinzufügen")
        print("2) Zusammenfassung anzeigen")
        print("q) Beenden")

        auswahl = input("Auswahl: ").strip().lower()

        if auswahl == "1":
            ausgabe_hinzufuegen()

        elif auswahl == "2":
            zusammenfassung_anzeigen()

        elif auswahl == "q":
            print("Programm beendet.")
            break

        else:
            print("Ungültige Eingabe.")


if __name__ == "__main__":
    hauptmenue()
