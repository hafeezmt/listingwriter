"""Runtime settings.

Values can be overridden with environment variables so the app can be tuned
without editing the source.
"""

import os


def _env_float(name, default):
    try:
        return float(os.environ.get(name, default))
    except (TypeError, ValueError):
        return float(default)


MODEL = os.environ.get("LISTINGWRITER_MODEL", "gemma4:e2b-it-qat")
TEMPERATURE = _env_float("LISTINGWRITER_TEMPERATURE", 0.6)
REPEAT_PENALTY = _env_float("LISTINGWRITER_REPEAT_PENALTY", 1.15)

LIMITS = {"full": 300, "whatsapp": 130, "instagram": 130}

PROPERTY_TYPES = [
    "House",
    "Flat / Apartment",
    "Duplex",
    "Bungalow",
    "Land",
    "Shop / Office",
    "Hostel / Self-contain",
]
TONES = ["Professional", "Friendly", "Luxury"]
STATUS_WRITING = "Writing your listing..."
STATUS_WAITING = "Waiting..."

LANGUAGES = ["English", "Nigerian Pidgin", "Hausa", "Yoruba", "Igbo"]
