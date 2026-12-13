from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

# WB reports ISO 4217 numeric codes, Ozon reports alphabetic ones.
_CURRENCY_SYMBOLS = {
    "RUB": "₽",
    "643": "₽",
    "BYN": "Br",
    "933": "Br",
    "KZT": "₸",
    "398": "₸",
    "EUR": "€",
    "978": "€",
    "USD": "$",
    "840": "$",
    "CNY": "¥",
    "156": "¥",
}


def currency_symbol(code: object) -> str:
    key = str(code or "").strip().upper()
    if key in {"", "0", "NONE"}:
        key = "RUB"
    return _CURRENCY_SYMBOLS.get(key, key)


def parse_amount(value: object) -> Decimal:
    """Return a Decimal for a number, numeric string or Ozon money object."""
    if isinstance(value, dict):
        value = value.get("amount")
    if value is None:
        return Decimal("0")
    try:
        return Decimal(str(value).replace(",", ".").strip())
    except (InvalidOperation, ValueError):
        return Decimal("0")


def format_money(amount: object, currency: object = "RUB") -> str:
    """Format a positive amount for Telegram; empty when there is nothing to show."""
    value = parse_amount(amount)
    if value <= 0:
        return ""

    total_cents = int(
        (value * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP)
    )
    whole, cents = divmod(total_cents, 100)
    text = f"{whole:,}".replace(",", "\u00a0")
    if cents:
        text += f",{cents:02d}"
    return f"{text}\u00a0{currency_symbol(currency)}"


def format_kopecks(kopecks: object, currency: object = 643) -> str:
    """Format WB amounts, which are reported in kopecks."""
    try:
        value = int(kopecks or 0)
    except (TypeError, ValueError):
        return ""
    if value <= 0:
        return ""
    return format_money(Decimal(value) / 100, currency)
