"""Small text helpers shared by the app and the tests."""

import re

NAIRA = "₦"


def fix_price(price):
    """Prefix a bare number with the naira sign, leaving the rest untouched."""
    price = (price or "").strip()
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
