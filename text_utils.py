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
