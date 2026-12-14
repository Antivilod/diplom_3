"""Номер заказа сравниваем целиком, без префикса и ведущих нулей."""
import re


def number(text):
    match = re.fullmatch(r"#?\s*([0-9]+)", text.strip())
    if match:
        return int(match.group(1)) or None


def contains_order(cards, expected):
    if not expected:
        return False
    return any(number(line) == expected
               for card in cards for line in card.splitlines()
               if line.strip().startswith("#"))
