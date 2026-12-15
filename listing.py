"""Core listing logic, kept separate from the Gradio UI."""

from text_utils import fix_price

POST_TYPES = ("full", "whatsapp", "instagram")


class ListingInputError(ValueError):
    """Raised when the property form is missing or has invalid values."""


def _text(value):
    return str(value).strip() if value is not None else ""


def _whole_number(value, label):
    try:
        number = int(float(value or 0))
    except (TypeError, ValueError):
        raise ListingInputError(f"{label} must be a number.")
    if number < 0:
        raise ListingInputError(f"{label} cannot be negative.")
    return number


def build_details(prop_type, location, price, bedrooms, bathrooms,
                  features, tone, agent_name, phone):
    """Turn the form fields into the property details block sent to the model."""
    location = _text(location)
    price = _text(price)
    if not location or not price:
        raise ListingInputError(
            "Please fill in at least the location and the price."
        )

    bedrooms = _whole_number(bedrooms, "Bedrooms")
    bathrooms = _whole_number(bathrooms, "Bathrooms")
    contact = " - ".join(
        part for part in (_text(agent_name), _text(phone)) if part
    ) or "Not provided"

    return (
        f"Property type: {_text(prop_type) or 'House'}\n"
        f"Location: {location}\n"
        f"Price: {fix_price(price)}\n"
        f"Bedrooms: {bedrooms}\n"
        f"Bathrooms: {bathrooms}\n"
        f"Features: {_text(features) or 'Not given'}\n"
        f"Tone: {_text(tone) or 'Professional'}\n"
        f"Contact: {contact}\n"
    )


def write_posts(details, language, ask_fn):
    """Generate every post type, returning a mapping of task to text."""
    return {task: ask_fn(task, details, language) for task in POST_TYPES}
