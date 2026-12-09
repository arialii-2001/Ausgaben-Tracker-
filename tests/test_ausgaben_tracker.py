
import unittest
from decimal import Decimal

from ausgaben_tracker import ausgaben_auswerten


class TestAusgabenAuswerten(unittest.TestCase):

    def setUp(self):
        self.ausgaben = [
            {
                "kategorie": "essen",
                "betrag": Decimal("10.50")
            },
            {
                "kategorie": "essen",
                "betrag": Decimal("20.00")
            },
            {
                "kategorie": "verkehr",
                "betrag": Decimal("5.00")
            }
        ]

    def test_gesamtbetrag(self):
        gesamt, _ = ausgaben_auswerten(self.ausgaben)
        self.assertEqual(gesamt, Decimal("35.50"))

    def test_kategorie_summe(self):
        _, kategorien = ausgaben_auswerten(self.ausgaben)

        self.assertEqual(
            kategorien["essen"],
            Decimal("30.50")
        )

        self.assertEqual(
            kategorien["verkehr"],
            Decimal("5.00")
        )

    def test_leere_liste(self):
        gesamt, kategorien = ausgaben_auswerten([])

        self.assertEqual(gesamt, Decimal("0.00"))
        self.assertEqual(kategorien, {})


if __name__ == "__main__":
    unittest.main()
