import unittest

from app.money import currency_symbol, format_kopecks, format_money

NBSP = "\u00a0"


class MoneyFormattingTests(unittest.TestCase):
    def test_wb_kopecks_are_rendered_in_rubles(self):
        self.assertEqual(
            format_kopecks(125000, 643), f"1{NBSP}250{NBSP}₽"
        )
        self.assertEqual(format_kopecks(99900, 643), f"999{NBSP}₽")

    def test_zero_and_invalid_amounts_are_omitted(self):
        for value in (0, None, "", "not-a-number"):
            self.assertEqual(format_kopecks(value, 643), "")
            self.assertEqual(format_money(value, "RUB"), "")

    def test_ozon_string_and_money_object_amounts(self):
        self.assertEqual(
            format_money("1250.50", "RUB"),
            f"1{NBSP}250,50{NBSP}₽",
        )
        self.assertEqual(
            format_money({"amount": "99.90", "currency": "RUB"}),
            f"99,90{NBSP}₽",
        )

    def test_currency_codes_are_mapped(self):
        self.assertEqual(currency_symbol(643), "₽")
        self.assertEqual(currency_symbol("BYN"), "Br")
        self.assertEqual(currency_symbol(None), "₽")

    def test_rounding_keeps_two_decimals(self):
        self.assertEqual(
            format_money("0.005"), f"0,01{NBSP}₽"
        )
