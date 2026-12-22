"""Small text helpers shared by the app and the tests."""

import re

NAIRA = "₦"

_UNIT_VALUES = {
    "k": 1_000,
    "m": 1_000_000,
    "million": 1_000_000,
    "bn": 1_000_000_000,
    "billion": 1_000_000_000,
}
_PRICE_UNIT = re.compile(
    r"(\d+(?:[.,]\d+)?)\s*(bn|million|billion|k|m)\b", re.IGNORECASE
)


def expand_price(price):
    """Expand shorthand amounts such as ``1.5m`` into ``1,500,000``."""
    def replace(match):
        number = float(match.group(1).replace(",", ""))
        value = number * _UNIT_VALUES[match.group(2).lower()]
        return f"{value:,.0f}"

    return _PRICE_UNIT.sub(replace, str(price or ""))


def fix_price(price):
    """Expand shorthand and prefix a bare number with the naira sign."""
    price = expand_price((price or "").strip())
    if price and price[0].isdigit():
        price = NAIRA + price
    return price


def clean(text):
    """Remove model artifacts (guillemets and code fences) from generated text."""
    return (text or "").replace("«", "").replace("```", "").strip()


def slugify(text):
    """Turn a title into a lowercase, hyphenated slug."""
    slug = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return slug or "listing"


def truncate(text, limit):
    """Shorten text to at most ``limit`` characters, adding an ellipsis."""
    text = (text or "").strip()
    if limit <= 0:
        return ""
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def format_contact(agent_name, phone):
    """Join an agent name and phone number, or return a placeholder."""
    parts = [
        str(part).strip()
        for part in (agent_name, phone)
        if part is not None and str(part).strip()
    ]
    return " - ".join(parts) or "Not provided"
