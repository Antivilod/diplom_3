"""Локальная регрессия без обращения к сервису и браузеру."""
import unittest
from pages.order_numbers import number, contains_order


class OrderNumberTests(unittest.TestCase):
    def test_exact_card(self):
        self.assertTrue(contains_order(["#88", "#000123\nБургер\n950"], 123))

    def test_foreign_or_partial(self):
        self.assertFalse(contains_order(["#1234", "#12\n123", "#99"], 123))

    def test_no_order(self):
        self.assertFalse(contains_order([], 123))
        self.assertFalse(contains_order(["#0000"], None))

    def test_modal(self):
        self.assertEqual(number(" 000123 "), 123)
        for text in ("", "0000", "ожидание", "12 34", "#123a"):
            self.assertIsNone(number(text))
